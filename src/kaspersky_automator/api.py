import pywinauto.timings
from pywinauto.application import Application
from .config import APP_CONFIG


class KasperskyAutomator:
    def __init__(self):
        """Initializes the KasperskyAutomator by setting up configuration."""
        self.path = "C:\\Program Files (x86)\\Kaspersky Lab\\Kaspersky Internet Security 21.3\\avpui.exe"
        self.title = "Kaspersky Total Security"
        self.app_config = APP_CONFIG
        self.app = None
        self.main_window = None

    def _navigate_to_page(self, page_name: str) -> None:
        """Navigates to a main page from the primary dashboard.

        This helper method first ensures the UI is on the main menu by calling
        _return_to_main_menu(). It then finds and clicks the specified tile
        (e.g., 'scan', 'update') using the configuration from self.app_config
        to navigate to the desired page.

        Args:
            page_name (str): The name of the page to navigate to. Must be a
                             valid key in `self.app_config['main_tiles']`
                             (e.g., 'scan', 'update').

        Raises:
            KeyError: If the page_name is not found in the config dictionary.
            pywinauto.findwindows.ElementNotFoundError: If the tile or its
                                                        button cannot be found.
        """
        try:
            self._return_to_main_menu()
            config = self.app_config['main_tiles'][page_name]
            tile = self.main_window.child_window(class_name=config['class_name'])
            tile.wait('visible ready', timeout=5)
            button = tile.child_window(**config['button_props'])
            button.click()

        except KeyError:
            raise KeyError(f"Page: {page_name} not found.")
        except pywinauto.timings.TimeoutError:
            raise Exception("Timed out waiting for the page or one of its elements.")
        except Exception as e:
            raise Exception(f"An unexpected error occurred: {e}")

    def _return_to_main_menu(self) -> None:
        """Returns to the main dashboard by clicking the 'Back' button, if present.

        This method safely checks for the existence of the 'Back' button. If
        the button is found (implying the app is on a sub-page), it clicks it
        to return to the main view. If the button is not found, it does nothing,
        assuming the app is already on the main page.
        """
        try:
            config = self.app_config['main_tiles']['back']
            back_btn = self.main_window.child_window(**config['button_props'])

            if back_btn.exists(timeout=2):
                back_btn.click()

        except Exception as e:
            pass

    def start(self) -> bool:
        """
        Starts and connects to the Kaspersky application. Must be called first.

        Returns:
            bool: True if the kaspersky starts successfully, otherwise False.

        Raises:
            pywinauto.application.AppStartError: If kaspersky didn't start successfully.
            pywinauto.timings.TimeoutError: If the program couldn't find the kaspersky window.
            Exception: If any other exception occurs.
        """
        try:
            self.app = Application(backend="uia").start(self.path, timeout=10)
            self.app.connect(title=self.title, timeout=10)
            self.main_window = self.app.window(title=self.title)
            self.main_window.wait('visible ready', timeout=10)

            return True

        except pywinauto.application.AppStartError:
            raise Exception("Kaspersky didn't started.")
        except pywinauto.timings.TimeoutError:
            raise Exception("Timed out waiting for Kaspersky window.")
        except Exception as e:
            raise Exception(f"An unexpected error occurred: {e}")

    def run_scan(self, scan_type: str, target_path: str = None) -> bool:
        """Runs a specified type of scan.

        This is a generic method to initiate various scans available in Kaspersky.
        It navigates to the scan page and uses the configuration from the
        app_config dictionary. It includes handling for the 'selective' scan type, which requires a target path.

        Args:
            scan_type (str): The type of scan to run. Must be a valid key
                             in the app_config's scan dictionary
                             (e.g., "basic", "full", "selective").
            target_path (str, optional): The absolute path to a file or folder,
                                         required only for the 'selective' scan.
                                         Defaults to None.

        Returns:
            bool: True if the scan starts successfully, otherwise False.

        Raises:
            ValueError: If the provided scan_type is invalid or if target_path
                        is not provided for a selective scan.
            pywinauto.timings.TimeoutError: If a UI element does not appear
                                            within the specified timeout.
            pywinauto.findwindows.ElementNotFoundError: If a required UI element
                                                        cannot be found.
        """
        if scan_type not in self.app_config['commands']['scan']:
            raise ValueError(f"Invalid scan type: {scan_type}")

        try:
            self._navigate_to_page("scan")
            scan_config = self.app_config['commands']['scan'][scan_type]
            scan_pane = self.main_window.child_window(class_name=scan_config['pane_class'])
            scan_pane.wait('visible ready', timeout=2)

            if scan_type == 'selective':
                if not target_path:
                    raise ValueError("target_path is required for selective scan.")

                scan_pane.child_window(**scan_config['select_button_props']).click()
                dialog_config = scan_config['path_selection_dialog']
                dialog = self.main_window.child_window(**dialog_config['dialog_props'])
                dialog.wait('visible ready', timeout=2)

                dialog.child_window(**dialog_config['textbox_props']).set_text(target_path)
                dialog.child_window(**dialog_config['confirm_button_props']).click()

            run_button = scan_pane.child_window(**scan_config['run_button_props'])
            run_button.click()

            return True

        except ValueError:
            raise ValueError("Invalid scan type or target path.")
        except pywinauto.timings.TimeoutError:
            raise Exception("Timed out waiting for the page or one of its elements.")
        except pywinauto.findwindows.ElementNotFoundError:
            raise Exception("A required UI element was not found.")
        except Exception as e:
            raise Exception(f"An unexpected error occurred: {e}")

    def update_database(self) -> bool:
        """Navigates to the update page and starts the database update process.

        This method automates the entire process of updating the Kaspersky
        virus database. It navigates to the update screen, waits for the UI
        to be ready, clicks the 'Run Update' button, and updates the
        internal state of the class. The entire operation is wrapped in
        exception handling to prevent crashes.

        Returns:
            bool: True if the update was started successfully, False otherwise.
        """
        try:
            self._navigate_to_page("update")
            update_config = self.app_config['commands']['update']
            update_pane = self.main_window.child_window(class_name=update_config['pane_class'])
            update_pane.wait('visible ready', timeout=2)

            run_button = update_pane.child_window(**update_config['run_button_props'])
            run_button.click()

            return True

        except pywinauto.timings.TimeoutError:
            raise Exception("Timed out waiting for the page or one of its elements.")
        except pywinauto.findwindows.ElementNotFoundError:
            raise Exception("A required UI element was not found.")
        except Exception as e:
            raise Exception(f"An unexpected error occurred: {e}")

    def fetch_scan_status(self) -> str:
        """Navigates to the scan page and retrieves the status text.

        This method navigates to the scan page and returns the scan information.

        Returns:
            str: A formatted string containing the current scan status, or a
                 message indicating that the status text or the pane was not found.
        """
        self._navigate_to_page("scan")
        for scan_type, scan_config in self.app_config['commands']['scan'].items():
            try:
                pane = self.main_window.child_window(class_name=scan_config["pane_class"])
                if pane.exists(timeout=1):
                    stop_button = pane.child_window(**scan_config['stop_button_props'])
                    if stop_button.is_visible():
                        status_label = pane.child_window(**scan_config['status_text_props'])
                        return f"[{scan_type.capitalize()}] scan: {status_label.window_text()}"

            except (pywinauto.timings.TimeoutError, pywinauto.findwindows.ElementNotFoundError):
                continue

        return "No active scan is detected."

    def fetch_update_status(self) -> str:
        """Navigates to the update page and retrieves the status text.

        This method navigates to the update page, and returns the database update information.

        Returns:
            str: The status text as a string if found.
        """
        try:
            self._navigate_to_page("update")
            update_config = self.app_config['commands']['update']
            pane = self.main_window.child_window(class_name=update_config['pane_class'])
            pane.wait('visible ready', timeout=2)

            status_label = pane.child_window(**update_config['status_text_props'])
            status_text = status_label.window_text()

            return status_text

        except pywinauto.findwindows.ElementNotFoundError:
            raise Exception("A required UI element was not found.")
        except pywinauto.timings.TimeoutError:
            raise Exception("Timed out waiting for the page or one of its elements.")

    def stop_scan(self) -> dict[str, str | bool]:
        """Finds and stops any currently active Kaspersky scan.

        This method navigates to the scan page and iterates through all possible
        scan types defined in the config. It determines which scan is active
        by finding a visible 'Stop' button and clicks it.

        Returns:
            dict: A dictionary containing the status of the operation.
                  Example on success: {'is_stopped': True, 'scan_type': 'basic'}
                  Example on failure: {'is_stopped': False, 'scan_type': None}
        """
        stop_status = {
            "is_stopped": False,
            "scan_type": None
        }
        self._navigate_to_page("scan")
        for scan_type, scan_config in self.app_config['commands']['scan'].items():
            try:
                pane = self.main_window.child_window(class_name=scan_config["pane_class"])
                if pane.exists(timeout=1):
                    stop_button = pane.child_window(**scan_config['stop_button_props'])
                    if stop_button.is_visible():
                        stop_button.click()
                        stop_button.wait_not('visible', timeout=2)

                        stop_status['is_stopped'] = True
                        stop_status['scan_type'] = scan_type

                        return stop_status

            except (pywinauto.timings.TimeoutError, pywinauto.findwindows.ElementNotFoundError):
                continue

        return stop_status