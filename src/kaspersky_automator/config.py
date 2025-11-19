APP_CONFIG = {
    "main_tiles": {
        "scan": {
            "class_name": "ScanTile",
            "button_props": {
                "auto_id": "PART_Tile",
                "class_name": "Button"
            }
        },
        "update": {
            "class_name": "UpdateTile",
            "button_props": {
                "class_name": "Button"
            }
        },
        "back": {
            "button_props": {
                "auto_id": "BrowseBack",
                "class_name": "Button"
            }
        }
    },
    "commands": {
        "scan": {
            "basic": {
                "pane_class": "PrimaryScanView",
                "run_button_props": {
                    "title": "Run scan",
                    "class_name": "Button"
                },
                "stop_button_props": {
                    "title": "Stop",
                    "class_name": "Button"
                },
                "status_text_props": {
                    "control_type": "Text",
                    "class_name": "TextBlock",
                    "title_re": "^Scanning: .*"
                },
                "is_running": False
            },
            "full": {
                "pane_class": "ScanTaskView",
                "run_button_props": {
                    "title": "Run scan",
                    "class_name": "Button"
                },
                "stop_button_props": {
                    "title": "Stop",
                    "class_name": "Button"
                },
                "status_text_props": {
                    "control_type": "Text",
                    "class_name": "TextBlock",
                    "title_re": "^Scanning: .*"
                },
                "is_running": False
            },
            "selective": {
                "pane_class": "CustomScanTaskView",
                "select_button_props": {
                    "title": "Select",
                    "class_name": "Button"
                },
                "run_button_props": {
                    "title": "Run scan",
                    "class_name": "Button"
                },
                "stop_button_props": {
                    "title": "Stop",
                    "class_name": "Button"
                },
                "status_text_props": {
                    "control_type": "Text",
                    "class_name": "TextBlock",
                    "title_re": "^Scanning: .*"
                },
                "is_running": False,
                "path_selection_dialog": {
                    "dialog_props": {
                        "class_name": "Window"
                    },
                    "textbox_props": {
                        "auto_id": "PART_TextBox",
                        "class_name": "TextBox"
                    },
                    "confirm_button_props": {
                        "title": "Select",
                        "class_name": "Button"
                    }
                }
            },
            "vulnerability": {
                "pane_class": "VulnerabilityScanTaskView",
                "run_button_props": {
                    "title": "Run scan",
                    "class_name": "Button"
                },
                "stop_button_props": {
                    "title": "Stop",
                    "class_name": "Button"
                },
                "status_text_props": {
                    "control_type": "Text",
                    "class_name": "TextBlock",
                    "title_re": "^Scanning: .*"
                },
                "is_running": False
            }
        },
        "update": {
            "pane_class": "Updater",
            "run_button_props": {
                "title": "Run update",
                "class_name": "Button"
            },
            "status_text_props": {
                "class_name": "Button",
                "title_re": ".* ago$"
            }
        }
    }
}