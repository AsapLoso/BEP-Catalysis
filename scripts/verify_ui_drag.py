#!/usr/bin/env python3
"""Automated end-to-end browser verification of tour card minimize/dock and pointer drag.

Spins up the BEP Mind Map server on an ephemeral port, loads the owner map
in headless Chrome/Edge via Selenium, and asserts that:
1. The tour panel renders with the minimize/dock button (#tour-dock-btn).
2. Clicking #tour-dock-btn toggles the .minimized CSS class and docks to bottom.
3. Clicking #tour-dock-btn again restores the full tour card.
4. Dragging the tour card header moves the panel coordinates.
"""

from __future__ import annotations

import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import socket
import subprocess
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def verify_ui():
    port = find_free_port()
    owner_map = REPO_ROOT / "research" / "manual_map_sessions_2026_10_22" / "owner_working_map" / "current_map.yaml"
    ref_map = REPO_ROOT / "research" / "manual_map_sessions_2026_10_22" / "owner_working_map" / "reference_map.yaml"

    cmd = [
        sys.executable, "-m", "mindmap.preview",
        "--host", "127.0.0.1",
        "--port", str(port),
        "--owner-map", str(owner_map),
        "--reference-map", str(ref_map),
        "--git-root", str(REPO_ROOT),
        "--no-browser",
    ]
    print(f"[verify_ui_drag] Starting preview server on 127.0.0.1:{port}...")
    server_proc = subprocess.Popen(cmd, cwd=str(REPO_ROOT), stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    # Wait for server to respond
    url = f"http://127.0.0.1:{port}/?mode=owner"
    max_wait = 60.0
    start_t = time.time()
    ready = False
    import urllib.request
    print(f"[verify_ui_drag] Waiting up to {max_wait}s for preview server to load snapshot and open port...")
    while time.time() - start_t < max_wait:
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/config", timeout=2.0) as resp:
                if resp.status == 200:
                    ready = True
                    break
        except Exception:
            time.sleep(1.0)
            elapsed = int(time.time() - start_t)
            if elapsed % 5 == 0:
                print(f"[verify_ui_drag] Still waiting for server startup... ({elapsed}s)")

    if not ready:
        server_proc.kill()
        out, err = server_proc.communicate()
        print("Server stdout:", out.decode("utf-8", errors="replace"))
        print("Server stderr:", err.decode("utf-8", errors="replace"))
        raise RuntimeError("Preview server did not become ready within timeout.")

    print(f"[verify_ui_drag] Preview server ready at {url}")

    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.action_chains import ActionChains

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1280,800")

    driver = None
    try:
        try:
            driver = webdriver.Chrome(options=options)
        except Exception as e:
            print(f"Chrome webdriver failed ({e}), trying Edge...")
            edge_opts = webdriver.EdgeOptions()
            edge_opts.add_argument("--headless=new")
            edge_opts.add_argument("--disable-gpu")
            driver = webdriver.Edge(options=edge_opts)

        print("[verify_ui_drag] Navigating to owner map URL...")
        driver.get(url)

        wait = WebDriverWait(driver, 20)
        # Wait for tree nodes to be laid out and rendered by ELK
        print("[verify_ui_drag] Waiting for graph nodes to render...")
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "tree-node")))
        time.sleep(1.0)

        btn_tour = wait.until(EC.element_to_be_clickable((By.ID, "btn-tour")))
        print("[verify_ui_drag] Clicking 'Guided Tour' button...")
        btn_tour.click()

        # Wait for tour panel to become visible (hidden class removed)
        try:
            tour_panel = wait.until(EC.visibility_of_element_located((By.ID, "tour-panel")))
        except Exception:
            print("[verify_ui_drag] Browser logs on failure:")
            for entry in driver.get_log("browser"):
                print("  ", entry)
            raise
        dock_btn = wait.until(EC.element_to_be_clickable((By.ID, "tour-dock-btn")))
        drag_handle = driver.find_element(By.ID, "tour-drag-handle")

        # Verify initial state: not minimized
        classes = tour_panel.get_attribute("class") or ""
        assert "minimized" not in classes, f"Expected tour panel not to be minimized initially, got: {classes}"
        assert "Minimize" in dock_btn.get_attribute("title")
        print("[verify_ui_drag] Initial tour panel verified (expanded).")

        # Test dock toggle: click minimize
        dock_btn.click()
        time.sleep(0.3)
        classes_after_click = tour_panel.get_attribute("class") or ""
        assert "minimized" in classes_after_click, f"Expected 'minimized' class after clicking dock button, got: {classes_after_click}"
        assert dock_btn.get_attribute("title") == "Expand panel"
        print("[verify_ui_drag] Dock toggle verified: panel is now minimized.")

        # Test undock toggle: click expand
        dock_btn.click()
        time.sleep(0.3)
        classes_restored = tour_panel.get_attribute("class") or ""
        assert "minimized" not in classes_restored, f"Expected 'minimized' class removed after expanding, got: {classes_restored}"
        assert dock_btn.get_attribute("title") == "Minimize panel"
        print("[verify_ui_drag] Undock toggle verified: panel is restored.")

        # Test pointer drag
        # Read initial position
        loc_start = tour_panel.location
        print(f"[verify_ui_drag] Panel initial position: x={loc_start['x']}, y={loc_start['y']}")

        # Drag handle by 60px right, 40px down
        actions = ActionChains(driver)
        actions.move_to_element(drag_handle)
        actions.click_and_hold()
        actions.move_by_offset(60, 40)
        actions.release()
        actions.perform()
        time.sleep(0.4)

        loc_end = tour_panel.location
        print(f"[verify_ui_drag] Panel position after drag: x={loc_end['x']}, y={loc_end['y']}")
        dx = loc_end["x"] - loc_start["x"]
        dy = loc_end["y"] - loc_start["y"]
        assert dx != 0 or dy != 0, f"Expected panel location to move after drag, but dx={dx}, dy={dy}"
        print(f"[verify_ui_drag] Drag interaction verified: moved by dx={dx}, dy={dy}")

        print("\nPASS -- UI tour dock and drag verified successfully in headless browser.")

    finally:
        if driver:
            try:
                driver.quit()
            except Exception:
                pass
        try:
            server_proc.kill()
        except Exception:
            pass


if __name__ == "__main__":
    verify_ui()
