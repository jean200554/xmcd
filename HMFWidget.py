    def _create_export_tab(self):
        """Create the export options tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)
        
        # Data export
        data_group = QGroupBox("💾 Data Export")
        data_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        data_layout = QVBoxLayout(data_group)
        
        self.export_csv_btn = QPushButton("💾 Export CSV")
        self.export_csv_btn.setStyleSheet("""
            QPushButton { 
                font-weight: bold; 
                padding: 10px; 
                background-color: #4CAF50; 
                color: white; 
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover { background-color: #45a049; }
        """)
        data_layout.addWidget(self.export_csv_btn)
        
        if PANDAS_AVAILABLE:
            self.export_excel_btn = QPushButton("📊 Export Excel")
            self.export_excel_btn.setStyleSheet("""
                QPushButton { 
                    font-weight: bold; 
                    padding: 10px; 
                    background-color: #FF9800; 
                    color: white; 
                    border: none;
                    border-radius: 4px;
                }
                QPushButton:hover { background-color: #F57C00; }
            """)
            data_layout.addWidget(self.export_excel_btn)
        
        layout.addWidget(data_group)
        
        # Report generation
        report_group = QGroupBox("📄 Report Generation")
        report_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        report_layout = QVBoxLayout(report_group)
        
        self.report_title_edit = QLineEdit()
        self.report_title_edit.setPlaceholderText("Report title...")
        self.report_title_edit.setText("XMCD Analysis Report")
        report_layout.addWidget(self.report_title_edit)
        
        self.generate_report_btn = QPushButton("📄 Generate Report")
        self.generate_report_btn.setStyleSheet("""
            QPushButton { 
                font-weight: bold; 
                padding: 10px; 
                background-color: #9C27B0; 
                color: white; 
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover { background-color: #7B1FA2; }
        """)
        report_layout.addWidget(self.generate_report_btn)
        
        layout.addWidget(report_group)
        
        layout.addStretch()
        return widget
    
    def _connect_signals(self):
        """Connect all UI signals to their handlers."""
        try:
            # File browsing
            self.up_browse_btn.clicked.connect(self._browse_up_file)
            self.down_browse_btn.clicked.connect(self._browse_down_file)
            self.interleaved_browse_btn.clicked.connect(self._browse_interleaved_file)
            
            # Mode switching
            self.mode_combo.currentTextChanged.connect(self._update_file_inputs)
            
            # Loading
            self.load_add_btn.clicked.connect(self._load_and_add_dataset)
            
            # Dataset management
            self.remove_dataset_btn.clicked.connect(self._remove_selected_dataset)
            self.clear_all_btn.clicked.connect(self._clear_all_datasets)
            self.toggle_visibility_btn.clicked.connect(self._toggle_dataset_visibility)
            
            # Plot controls
            self.show_up_cb.toggled.connect(self._update_plot)
            self.show_down_cb.toggled.connect(self._update_plot)
            self.show_xmcd_cb.toggled.connect(self._update_plot)
            self.marker_mode_cb.toggled.connect(self._toggle_marker_mode)
            self.coord_display_cb.toggled.connect(self._toggle_coord_display)
            
            # Marker controls
            self.clear_markers_btn.clicked.connect(self._clear_all_markers)
            self.export_markers_btn.clicked.connect(self._export_markers)
            
            # Analysis tools
            self.find_peaks_btn.clicked.connect(self._find_peaks)
            self.clear_peaks_btn.clicked.connect(self._clear_peaks)
            self.calc_stats_btn.clicked.connect(self._calculate_statistics)
            
            # Export functions
            self.export_csv_btn.clicked.connect(self._export_csv)
            if hasattr(self, 'export_excel_btn'):
                self.export_excel_btn.clicked.connect(self._export_excel)
            self.generate_report_btn.clicked.connect(self._generate_report)
            
            print("All UI signals connected successfully")
            
        except Exception as e:
            print(f"Warning: Some signals could not be connected: {e}")
    
    def _update_file_inputs(self):
        """Update file input visibility based on scan mode."""
        try:
            is_separate = self.mode_combo.currentText() == "A/B Scan (Separate Files)"
            
            # Show/hide appropriate file inputs
            self.up_file_edit.setVisible(is_separate)
            self.up_browse_btn.setVisible(is_separate)
            self.down_file_edit.setVisible(is_separate)
            self.down_browse_btn.setVisible(is_separate)
            
            self.interleaved_file_edit.setVisible(not is_separate)
            self.interleaved_browse_btn.setVisible(not is_separate)
            
        except Exception as e:
            print(f"Error updating file inputs: {e}")
    
    def _setup_plot_interactivity(self):
        """Setup plot interactivity with proper error handling."""
        try:
            print("Setting up plot interactivity...")
            # Basic setup - more complex interactivity can be added later
            if hasattr(self.plot_window, 'setMouseTracking'):
                self.plot_window.setMouseTracking(True)
            print("Plot interactivity setup completed")
        except Exception as e:
            print(f"Warning: Could not setup plot interactivity: {e}")
    
    def _update_status(self, message):
        """Update status bar message."""
        try:
            self.status_label.setText(message)
            print(f"Status: {message}")
        except Exception:
            pass
    
    # File browsing methods
    def _browse_up_file(self):
        """Browse for UP polarization file."""
        try:
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Select UP Polarization File", "",
                "Data Files (*.txt *.dat *.csv *.xy);;All Files (*)"
            )
            if file_path:
                self.up_file_edit.setText(file_path)
                if not self.dataset_label_edit.text():
                    base_name = os.path.splitext(os.path.basename(file_path))[0]
                    self.dataset_label_edit.setText(f"Dataset_{base_name}")
        except Exception as e:
            QMessageBox.warning(self, "File Selection Error", f"Could not select file: {str(e)}")
    
    def _browse_down_file(self):
        """Browse for DOWN polarization file."""
        try:
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Select DOWN Polarization File", "",
                "Data Files (*.txt *.dat *.csv *.xy);;All Files (*)"
            )
            if file_path:
                self.down_file_edit.setText(file_path)
        except Exception as e:
            QMessageBox.warning(self, "File Selection Error", f"Could not select file: {str(e)}")
    
    def _browse_interleaved_file(self):
        """Browse for interleaved scan file."""
        try:
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Select Interleaved Scan File", "",
                "Data Files (*.txt *.dat *.csv *.xy);;All Files (*)"
            )
            if file_path:
                self.interleaved_file_edit.setText(file_path)
                if not self.dataset_label_edit.text():
                    base_name = os.path.splitext(os.path.basename(file_path))[0]
                    self.dataset_label_edit.setText(f"Dataset_{base_name}")
        except Exception as e:
            QMessageBox.warning(self, "File Selection Error", f"Could not select file: {str(e)}")
    
    # Data loading and processing
    def _load_and_add_dataset(self):
        """Load data and add to dataset collection."""
        try:
            # Get processing parameters
            norm_method = self.norm_combo.currentText()
            xmcd_method = self.xmcd_combo.currentText()
            offset = self.offset_spin.value()
            dataset_label = self.dataset_label_edit.text().strip()
            
            if not dataset_label:
                dataset_label = f"Dataset_{self.dataset_counter}"
            
            self._update_status(f"Loading {dataset_label}...")
            
            # Load raw data based on mode
            if self.mode_combo.currentText() == "A/B Scan (Separate Files)":
                up_file = self.up_file_edit.text().strip()
                down_file = self.down_file_edit.text().strip()
                
                if not up_file or not down_file:
                    QMessageBox.warning(self, "Input Error", "Please select both UP and DOWN files.")
                    return
                
                raw_data = self.loader.load_separate_files(up_file, down_file)
            else:
                interleaved_file = self.interleaved_file_edit.text().strip()
                
                if not interleaved_file:
                    QMessageBox.warning(self, "Input Error", "Please select an interleaved scan file.")
                    return
                
                raw_data = self.loader.load_interleaved(interleaved_file)
            
            # Process data
            processed_data = self.processor.process_data(raw_data, norm_method, xmcd_method, offset)
            
            # Store dataset
            dataset_id = f"ds_{self.dataset_counter}"
            self.datasets[dataset_id] = {
                'label': dataset_label,
                'raw_data': raw_data,
                'processed_data': processed_data,
                'visible': True,
                'color': self.colors[(self.dataset_counter - 1) % len(self.colors)]
            }
            
            # Add to dataset list
            list_item = QListWidgetItem(f"{dataset_label} [{dataset_id}]")
            list_item.setData(Qt.UserRole, dataset_id)
            self.dataset_list.addItem(list_item)
            
            # Update plot
            self._update_plot()
            
            # Update UI
            self.dataset_counter += 1
            self._update_status(f"Successfully loaded {dataset_label}")
            
            # Clear file inputs for next dataset
            self._clear_file_inputs()
            
            QMessageBox.information(self, "Success", f"Dataset '{dataset_label}' loaded successfully!")
            
        except Exception as e:
            error_msg = f"Error loading dataset: {str(e)}"
            self._update_status(error_msg)
            QMessageBox.critical(self, "Loading Error", error_msg)
    
    def _clear_file_inputs(self):
        """Clear file input fields."""
        self.up_file_edit.clear()
        self.down_file_edit.clear()
        self.interleaved_file_edit.clear()
        self.dataset_label_edit.clear()
    
    def _update_plot(self):
        """Update the main plot with all visible datasets."""
        try:
            if not hasattr(self.plot_window, 'clearCurves'):
                print("Warning: Plot window does not support curve operations")
                return
            
            # Clear existing curves
            self.plot_window.clearCurves()
            self.plot_curves.clear()
            
            show_up = self.show_up_cb.isChecked()
            show_down = self.show_down_cb.isChecked()
            show_xmcd = self.show_xmcd_cb.isChecked()
            
            # Plot each visible dataset
            for dataset_id, dataset in self.datasets.items():
                if not dataset['visible']:
                    continue
                
                processed = dataset['processed_data']
                color = dataset['color']
                label = dataset['label']
                
                energy = processed['energy']
                
                # Plot curves based on visibility settings
                if show_up:
                    curve_id = f"{dataset_id}_up"
                    self.plot_window.addCurve(energy, processed['norm_up'], 
                                            legend=f"{label} UP", 
                                            color=color, 
                                            linestyle='-')
                    self.plot_curves[curve_id] = True
                
                if show_down:
                    curve_id = f"{dataset_id}_down"
                    self.plot_window.addCurve(energy, processed['norm_down'], 
                                            legend=f"{label} DOWN", 
                                            color=color, 
                                            linestyle='--')
                    self.plot_curves[curve_id] = True
                
                if show_xmcd:
                    curve_id = f"{dataset_id}_xmcd"
                    # Use a different color for XMCD (darker variant)
                    xmcd_color = self._get_darker_color(color)
                    self.plot_window.addCurve(energy, processed['xmcd'], 
                                            legend=f"{label} XMCD", 
                                            color=xmcd_color, 
                                            linestyle='-', 
                                            linewidth=2)
                    self.plot_curves[curve_id] = True
            
            # Add markers to plot
            self._add_markers_to_plot()
            
            # Refresh plot
            if hasattr(self.plot_window, 'replot'):
                self.plot_window.replot()
            
            self._update_status(f"Plot updated with {len([d for d in self.datasets.values() if d['visible']])} visible datasets")
            
        except Exception as e:
            print(f"Error updating plot: {e}")
            self._update_status(f"Error updating plot: {str(e)}")
    
    def _get_darker_color(self, color):
        """Get a darker variant of the given color for XMCD curves."""
        color_map = {
            'blue': 'darkblue',
            'red': 'darkred', 
            'green': 'darkgreen',
            'orange': 'darkorange',
            'purple': 'darkviolet',
            'brown': 'saddlebrown',
            'pink': 'deeppink',
            'gray': 'dimgray',
            'olive': 'darkolivegreen',
            'cyan': 'darkcyan'
        }
        return color_map.get(color, color)
    
    def _add_markers_to_plot(self):
        """Add markers to the plot."""
        try:
            # Add manual markers
            for marker in self.markers:
                if hasattr(self.plot_window, 'addMarker'):
                    self.plot_window.addMarker(
                        marker['x'], marker['y'],
                        legend=f"Marker_{marker['id']}",
                        color='red',
                        symbol='o'
                    )
            
            # Add auto markers
            for marker in self.auto_markers:
                if hasattr(self.plot_window, 'addMarker'):
                    self.plot_window.addMarker(
                        marker['x'], marker['y'],
                        legend=f"Peak_{marker['id']}",
                        color='blue',
                        symbol='s'
                    )
        except Exception as e:
            print(f"Could not add markers to plot: {e}")
    
    # Dataset management methods
    def _remove_selected_dataset(self):
        """Remove the selected dataset."""
        try:
            current_item = self.dataset_list.currentItem()
            if not current_item:
                QMessageBox.information(self, "No Selection", "Please select a dataset to remove.")
                return
            
            dataset_id = current_item.data(Qt.UserRole)
            dataset_label = self.datasets[dataset_id]['label']
            
            reply = QMessageBox.question(self, "Confirm Removal", 
                                       f"Remove dataset '{dataset_label}'?",
                                       QMessageBox.Yes | QMessageBox.No)
            
            if reply == QMessageBox.Yes:
                # Remove from storage
                del self.datasets[dataset_id]
                
                # Remove from list
                row = self.dataset_list.row(current_item)
                self.dataset_list.takeItem(row)
                
                # Update plot
                self._update_plot()
                self._update_status(f"Removed dataset: {dataset_label}")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to remove dataset: {str(e)}")
    
    def _clear_all_datasets(self):
        """Clear all datasets."""
        try:
            if not self.datasets:
                QMessageBox.information(self, "No Data", "No datasets to clear.")
                return
            
            reply = QMessageBox.question(self, "Confirm Clear", 
                                       f"Clear all {len(self.datasets)} datasets?",
                                       QMessageBox.Yes | QMessageBox.No)
            
            if reply == QMessageBox.Yes:
                self.datasets.clear()
                self.dataset_list.clear()
                self.plot_curves.clear()
                self.markers.clear()
                self.auto_markers.clear()
                
                # Clear plot
                if hasattr(self.plot_window, 'clearCurves'):
                    self.plot_window.clearCurves()
                    if hasattr(self.plot_window, 'replot'):
                        self.plot_window.replot()
                
                self._update_marker_count()
                self._update_status("All datasets cleared")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to clear datasets: {str(e)}")
    
    def _toggle_dataset_visibility(self):
        """Toggle visibility of selected dataset."""
        try:
            current_item = self.dataset_list.currentItem()
            if not current_item:
                QMessageBox.information(self, "No Selection", "Please select a dataset.")
                return
            
            dataset_id = current_item.data(Qt.UserRole)
            dataset = self.datasets[dataset_id]
            
            # Toggle visibility
            dataset['visible'] = not dataset['visible']
            
            # Update plot
            self._update_plot()
            
            status = "visible" if dataset['visible'] else "hidden"
            self._update_status(f"Dataset '{dataset['label']}' is now {status}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to toggle visibility: {str(e)}")
    
    # Marker and analysis methods
    def _toggle_marker_mode(self, enabled):
        """Toggle marker placement mode."""
        self.marker_mode_enabled = enabled
        self._update_status(f"Marker mode {'enabled' if enabled else 'disabled'}")
    
    def _toggle_coord_display(self, enabled):
        """Toggle coordinate display."""
        self.coord_tooltip_enabled = enabled
        if not enabled:
            self._xPos.setText("X: ----")
            self._yPos.setText("Y: ----")
    
    def _clear_all_markers(self):
        """Clear all markers."""
        try:
            if not self.markers and not self.auto_markers:
                QMessageBox.information(self, "No Markers", "No markers to clear.")
                return
            
            self.markers.clear()
            self.auto_markers.clear()
            self.marker_list.clear()
            
            self._update_marker_count()
            self._update_plot()
            self._update_status("All markers cleared")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to clear markers: {str(e)}")
    
    def _update_marker_count(self):
        """Update marker count display."""
        count = len(self.markers) + len(self.auto_markers)
        self.marker_count_label.setText(f"Markers: {count}")
    
    def _find_peaks(self):
        """Find peaks in the selected or first dataset."""
        try:
            if not self.datasets:
                QMessageBox.information(self, "No Data", "Please load some datasets first.")
                return
            
            # Use first visible dataset
            first_dataset = None
            for dataset in self.datasets.values():
                if dataset['visible']:
                    first_dataset = dataset
                    break
            
            if not first_dataset:
                QMessageBox.information(self, "No Visible Data", "Please make at least one dataset visible.")
                return
            
            processed = first_dataset['processed_data']
            energy = processed['energy']
            xmcd = processed['xmcd']
            
            height_threshold = self.peak_height_spin.value()
            
            # Find peaks using analysis tools
            peaks = self.analysis_tools.find_peaks_simple(energy, xmcd, height_threshold)
            
            # Clear previous auto markers
            self.auto_markers.clear()
            
            # Add peak markers
            for i, peak_idx in enumerate(peaks):
                marker = {
                    'id': i + 1,
                    'x': energy[peak_idx],
                    'y': xmcd[peak_idx],
                    'type': 'peak'
                }
                self.auto_markers.append(marker)
            
            self._update_marker_count()
            self._update_marker_list()
            self._update_plot()
            
            self._update_status(f"Found {len(peaks)} peaks")
            
        except Exception as e:
            QMessageBox.critical(self, "Peak Detection Error", f"Failed to find peaks: {str(e)}")
    
    def _clear_peaks(self):
        """Clear auto-detected peaks."""
        try:
            self.auto_markers.clear()
            self._update_marker_count()
            self._update_marker_list()
            self._update_plot()
            self._update_status("Auto-detected peaks cleared")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to clear peaks: {str(e)}")
    
    def _update_marker_list(self):
        """Update the marker list widget."""
        self.marker_list.clear()
        
        # Add manual markers
        for marker in self.markers:
            item_text = f"Manual M{marker['id']}: X={marker['x']:.3f}, Y={marker['y']:.6f}"
            item = QListWidgetItem(item_text)
            self.marker_list.addItem(item)
        
        # Add auto markers
        for marker in self.auto_markers:
            item_text = f"Peak P{marker['id']}: X={marker['x']:.3f}, Y={marker['y']:.6f}"
            item = QListWidgetItem(item_text)
            self.marker_list.addItem(item)
    
    def _calculate_statistics(self):
        """Calculate and display statistics for all datasets."""
        try:
            if not self.datasets:
                QMessageBox.information(self, "No Data", "No datasets loaded for statistics.")
                return
            
            stats_text = "DATASET STATISTICS\n" + "="*50 + "\n\n"
            
            for dataset_id, dataset in self.datasets.items():
                processed = dataset['processed_data']
                stats = processed['statistics']
                
                stats_text += f"Dataset: {dataset['label']}\n"
                stats_text += f"Energy range: {stats['energy_range'][0]:.2f} - {stats['energy_range'][1]:.2f} eV\n"
                stats_text += f"UP range: {stats['up_range'][0]:.6f} - {stats['up_range'][1]:.6f}\n"
                stats_text += f"DOWN range: {stats['down_range'][0]:.6f} - {stats['down_range'][1]:.6f}\n"
                stats_text += f"XMCD range: {stats['xmcd_range'][0]:.6f} - {stats['xmcd_range'][1]:.6f}\n"
                stats_text += f"XMCD max |value|: {stats['xmcd_max_abs']:.6f}\n\n"
            
            self.stats_text.setPlainText(stats_text)
            self._update_status("Statistics calculated")
            
        except Exception as e:
            QMessageBox.critical(self, "Statistics Error", f"Failed to calculate statistics: {str(e)}")
    
    # Export methods
    def _export_markers(self):
        """Export marker data to file."""
        try:
            if not self.markers and not self.auto_markers:
                QMessageBox.information(self, "No Data", "No markers to export.")
                return
            
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Export Markers", "markers.csv",
                "CSV files (*.csv);;Text files (*.txt)"
            )
            
            if file_path:
                with open(file_path, 'w') as f:
                    f.write("Type,ID,X_Position_eV,Y_Value\n")
                    
                    for marker in self.markers:
                        f.write(f"Manual,{marker['id']},{marker['x']:.6f},{marker['y']:.6f}\n")
                    
                    for marker in self.auto_markers:
                        f.write(f"Peak,{marker['id']},{marker['x']:.6f},{marker['y']:.6f}\n")
                
                self._update_status(f"Exported {len(self.markers + self.auto_markers)} markers")
                QMessageBox.information(self, "Export Complete", f"Markers exported to:\n{file_path}")
        
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export markers: {str(e)}")
    
    def _export_csv(self):
        """Export data to CSV format."""
        try:
            if not self.datasets:
                QMessageBox.information(self, "No Data", "No datasets to export.")
                return
            
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Export Data", "xmcd_data.csv",
                "CSV files (*.csv)"
            )
            
            if file_path:
                with open(file_path, 'w') as f:
                    # Write header
                    header_cols = ['Energy_eV']
                    for dataset_id, dataset in self.datasets.items():
                    label = dataset['label']
                    processed = dataset['processed_data']
                    
                    data_dict[f'{label}_UP'] = processed['norm_up']
                    data_dict[f'{label}_DOWN'] = processed['norm_down']
                    data_dict[f'{label}_XMCD'] = processed['xmcd']
                
                # Create DataFrame and export
                df = pd.DataFrame(data_dict)
                df.to_excel(file_path, index=False)
                
                self._update_status(f"Excel data exported to {os.path.basename(file_path)}")
                QMessageBox.information(self, "Export Complete", f"Excel data exported to:\n{file_path}")
                
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export Excel: {str(e)}")
    
    def _generate_report(self):
        """Generate comprehensive analysis report."""
        try:
            if not self.datasets:
                QMessageBox.information(self, "No Data", "No datasets available for report generation.")
                return
            
            title = self.report_title_edit.text().strip()
            if not title:
                title = "XMCD Analysis Report"
            
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Generate Report", "xmcd_report.html",
                "HTML files (*.html);;Text files (*.txt)"
            )
            
            if file_path:
                if file_path.endswith('.html'):
                    self._generate_html_report(file_path, title)
                else:
                    self._generate_text_report(file_path, title)
        
        except Exception as e:
            QMessageBox.critical(self, "Report Error", f"Failed to generate report: {str(e)}")
    
    def _generate_html_report(self, file_path, title):
        """Generate HTML report."""
        try:
            import datetime
            
            html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{title}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .header {{ background-color: #f0f0f0; padding: 20px; border-radius: 8px; }}
        .section {{ margin: 20px 0; }}
        .dataset {{ border: 1px solid #ddd; margin: 10px 0; padding: 15px; border-radius: 5px; }}
        .stats {{ background-color: #f9f9f9; padding: 10px; font-family: monospace; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{title}</h1>
        <p>Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        <p>HMF XMCD Viewer - Enhanced Analysis Tool</p>
    </div>
    
    <div class="section">
        <h2>Dataset Summary</h2>
        <table>
            <tr>
                <th>Dataset</th>
                <th>Color</th>
                <th>Energy Range (eV)</th>
                <th>XMCD Range</th>
            </tr>
"""
            
            for dataset_id, dataset in self.datasets.items():
                processed = dataset['processed_data']
                stats = processed['statistics']
                
                html_content += f"""
            <tr>
                <td>{dataset['label']}</td>
                <td style="background-color: {dataset['color']}; color: white;">{dataset['color']}</td>
                <td>{stats['energy_range'][0]:.1f} - {stats['energy_range'][1]:.1f}</td>
                <td>{stats['xmcd_range'][0]:.6f} - {stats['xmcd_range'][1]:.6f}</td>
            </tr>
"""
            
            html_content += """
        </table>
    </div>
    
    <div class="section">
        <h2>Detailed Statistics</h2>
"""
            
            for dataset_id, dataset in self.datasets.items():
                processed = dataset['processed_data']
                stats = processed['statistics']
                
                html_content += f"""
        <div class="dataset">
            <h3>{dataset['label']}</h3>
            <div class="stats">
Energy Range: {stats['energy_range'][0]:.2f} - {stats['energy_range'][1]:.2f} eV
UP Signal Range: {stats['up_range'][0]:.6f} - {stats['up_range'][1]:.6f}
DOWN Signal Range: {stats['down_range'][0]:.6f} - {stats['down_range'][1]:.6f}
XMCD Range: {stats['xmcd_range'][0]:.6f} - {stats['xmcd_range'][1]:.6f}
XMCD Max |value|: {stats['xmcd_max_abs']:.6f}
            </div>
        </div>
"""
            
            # Add marker information if available
            if self.markers or self.auto_markers:
                html_content += """
    <div class="section">
        <h2>Markers</h2>
        <table>
            <tr>
                <th>Type</th>
                <th>ID</th>
                <th>X Position (eV)</th>
                <th>Y Value</th>
            </tr>
"""
                
                for marker in self.markers:
                    html_content += f"""
            <tr>
                <td>Manual</td>
                <td>M{marker['id']}</td>
                <td>{marker['x']:.3f}</td>
                <td>{marker['y']:.6f}</td>
            </tr>
"""
                
                for marker in self.auto_markers:
                    html_content += f"""
            <tr>
                <td>Peak</td>
                <td>P{marker['id']}</td>
                <td>{marker['x']:.3f}</td>
                <td>{marker['y']:.6f}</td>
            </tr>
"""
                
                html_content += """
        </table>
    </div>
"""
            
            html_content += """
    <div class="section">
        <hr>
        <p><small>Report generated by HMF XMCD Viewer - Enhanced Analysis Tool</small></p>
    </div>
</body>
</html>
"""
            
            with open(file_path, 'w') as f:
                f.write(html_content)
            
            self._update_status(f"HTML report generated: {os.path.basename(file_path)}")
            QMessageBox.information(self, "Report Generated", f"HTML report saved to:\n{file_path}")
            
        except Exception as e:
            raise Exception(f"HTML report generation failed: {str(e)}")
    
    def _generate_text_report(self, file_path, title):
        """Generate text report."""
        try:
            import datetime
            
            with open(file_path, 'w') as f:
                f.write(f"{title}\n")
                f.write("="*len(title) + "\n\n")
                f.write(f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("HMF XMCD Viewer - Enhanced Analysis Tool\n\n")
                
                f.write("DATASET SUMMARY\n")
                f.write("-"*50 + "\n")
                f.write(f"Total datasets: {len(self.datasets)}\n")
                f.write(f"Visible datasets: {len([d for d in self.datasets.values() if d['visible']])}\n")
                f.write(f"Total markers: {len(self.markers) + len(self.auto_markers)}\n\n")
                
                for dataset_id, dataset in self.datasets.items():
                    processed = dataset['processed_data']
                    stats = processed['statistics']
                    
                    f.write(f"Dataset: {dataset['label']}\n")
                    f.write(f"Color: {dataset['color']}\n")
                    f.write(f"Visible: {dataset['visible']}\n")
                    f.write(f"Energy range: {stats['energy_range'][0]:.2f} - {stats['energy_range'][1]:.2f} eV\n")
                    f.write(f"UP range: {stats['up_range'][0]:.6f} - {stats['up_range'][1]:.6f}\n")
                    f.write(f"DOWN range: {stats['down_range'][0]:.6f} - {stats['down_range'][1]:.6f}\n")
                    f.write(f"XMCD range: {stats['xmcd_range'][0]:.6f} - {stats['xmcd_range'][1]:.6f}\n")
                    f.write(f"XMCD max |value|: {stats['xmcd_max_abs']:.6f}\n\n")
                
                if self.markers or self.auto_markers:
                    f.write("MARKERS\n")
                    f.write("-"*50 + "\n")
                    
                    for marker in self.markers:
                        f.write(f"Manual M{marker['id']}: ({marker['x']:.3f}, {marker['y']:.6f})\n")
                    
                    for marker in self.auto_markers:
                        f.write(f"Peak P{marker['id']}: ({marker['x']:.3f}, {marker['y']:.6f})\n")
            
            self._update_status(f"Text report generated: {os.path.basename(file_path)}")
            QMessageBox.information(self, "Report Generated", f"Text report saved to:\n{file_path}")
            
        except Exception as e:
            raise Exception(f"Text report generation failed: {str(e)}")


def main():
    """Main function to run HMF XMCD Viewer as standalone application."""
    import sys
    
    app = QApplication(sys.argv)
    app.setApplicationName("HMF XMCD Viewer")
    app.setApplicationVersion("2.0")
    
    # Create and show main widget
    widget = HMFWidget()
    widget.show()
    
    # Center on screen
    try:
        screen = app.primaryScreen().availableGeometry()
        size = widget.geometry()
        widget.move(
            (screen.width() - size.width()) // 2,
            (screen.height() - size.height()) // 2
        )
    except:
        pass
    
    print("HMF XMCD Viewer started successfully!")
    print("Features available:")
    print("- Working file loading (interleaved and separate files)")
    print("- Multiple dataset overlay and comparison")
    print("- Peak detection and analysis")
    print("- Interactive markers and coordinate display")
    print("- Comprehensive data export (CSV, Excel, HTML reports)")
    print("- Statistical analysis")
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()items():
                        label = dataset['label']
                        header_cols.extend([f'{label}_UP', f'{label}_DOWN', f'{label}_XMCD'])
                    
                    f.write(','.join(header_cols) + '\n')
                    
                    # Write data
                    if self.datasets:
                        first_dataset = next(iter(self.datasets.values()))
                        energy = first_dataset['processed_data']['energy']
                        
                        for i, e in enumerate(energy):
                            row = [f'{e:.6f}']
                            
                            for dataset_id, dataset in self.datasets.items():
                                processed = dataset['processed_data']
                                row.extend([
                                    f'{processed["norm_up"][i]:.6f}',
                                    f'{processed["norm_down"][i]:.6f}',
                                    f'{processed["xmcd"][i]:.6f}'
                                ])
                            
                            f.write(','.join(row) + '\n')
                
                self._update_status(f"Data exported to {os.path.basename(file_path)}")
                QMessageBox.information(self, "Export Complete", f"Data exported to:\n{file_path}")
                
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export CSV: {str(e)}")
    
    def _export_excel(self):
        """Export data to Excel format."""
        try:
            if not PANDAS_AVAILABLE:
                QMessageBox.warning(self, "Not Available", "Excel export requires pandas library.")
                return
            
            if not self.datasets:
                QMessageBox.information(self, "No Data", "No datasets to export.")
                return
            
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Export Excel", "xmcd_data.xlsx",
                "Excel files (*.xlsx)"
            )
            
            if file_path:
                import pandas as pd
                
                # Create data dictionary
                data_dict = {}
                
                first_dataset = next(iter(self.datasets.values()))
                data_dict['Energy_eV'] = first_dataset['processed_data']['energy']
                
                for dataset_id, dataset in self.datasets.# HMFWidget.py - Complete Fixed Version with Working File Loading
# Integrates working file reading logic from original code with enhanced features

import os
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, 
    QPushButton, QLabel, QLineEdit, QComboBox, 
    QFileDialog, QMessageBox, QGroupBox, QTextEdit,
    QSplitter, QCheckBox, QSpinBox, QDoubleSpinBox,
    QTabWidget, QListWidget, QListWidgetItem,
    QTableWidget, QTableWidgetItem, QHeaderView,
    QApplication, QFrame, QSizePolicy
)
from PyQt5.QtCore import Qt, QTimer, QEvent, QPoint, pyqtSignal
from PyQt5.QtGui import QFont, QColor, QCursor

from PyMca5.PyMcaGui.plotting.PlotWindow import PlotWindow

# Import with proper error handling
try:
    from scipy.signal import savgol_filter, find_peaks, correlate
    SCIPY_AVAILABLE = True
    print("Info: scipy loaded successfully.")
except ImportError:
    SCIPY_AVAILABLE = False
    print("Warning: scipy not available. Some advanced features will be limited.")

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
    print("Info: pandas loaded successfully.")
except ImportError:
    PANDAS_AVAILABLE = False
    print("Warning: pandas not available. Excel export will be limited.")

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.drawing.image import Image as XLImage
    OPENPYXL_AVAILABLE = True
    print("Info: openpyxl loaded successfully.")
except ImportError:
    OPENPYXL_AVAILABLE = False
    print("Warning: openpyxl not available. Excel export will be limited.")


class HMFLoader:
    """HMF data loader using working file reading logic from original code."""
    
    def __init__(self):
        self.supported_formats = ['.txt', '.dat', '.csv', '.xy']
    
    def load_interleaved(self, file_path):
        """Load interleaved UP/DOWN scan from single file - WORKING METHOD."""
        try:
            print(f"Loading interleaved file: {file_path}")
            
            # Use direct NumPy loading method that works in original code
            try:
                print("Using direct NumPy loading for interleaved file...")
                data = np.loadtxt(file_path, delimiter=',', skiprows=1)
                
                energy_col = data[:, 0]
                n1c6_col = data[:, 1] if data.shape[1] > 1 else np.ones(len(data))
                n1c7_col = data[:, 2] if data.shape[1] > 2 else np.ones(len(data))
                
                # Separate alternating points (even=UP, odd=DOWN)
                up_indices = np.arange(0, len(data), 2)
                down_indices = np.arange(1, len(data), 2)
                
                min_length = min(len(up_indices), len(down_indices))
                up_indices = up_indices[:min_length]
                down_indices = down_indices[:min_length]
                
                result = {
                    'energy': energy_col[up_indices],
                    'up_i0': n1c7_col[up_indices],  # n1c7 is monitor
                    'up_i1': n1c6_col[up_indices],  # n1c6 is detector
                    'down_i0': n1c7_col[down_indices],
                    'down_i1': n1c6_col[down_indices],
                    'metadata': {
                        'file': os.path.basename(file_path),
                        'scan_type': 'interleaved',
                        'up_points': len(up_indices),
                        'down_points': len(down_indices),
                        'total_points': len(data)
                    }
                }
                
                print(f"Successfully loaded interleaved data: {min_length} data points each (UP/DOWN)")
                return result
                
            except Exception as e:
                print(f"NumPy loading failed: {e}")
                raise Exception(f"Could not load interleaved file with NumPy: {e}")
                
        except Exception as e:
            raise Exception(f"Failed to load interleaved file: {str(e)}")
    
    def load_separate_files(self, up_file, down_file):
        """Load UP and DOWN files separately - WORKING METHOD."""
        try:
            print(f"Loading A/B files: UP={up_file}, DOWN={down_file}")
            
            # Use direct NumPy loading that works in original system
            try:
                up_data = np.loadtxt(up_file, delimiter=',', skiprows=1)
                down_data = np.loadtxt(down_file, delimiter=',', skiprows=1)
                
                result = {
                    'energy': up_data[:, 0],
                    'up_i1': up_data[:, 1] if up_data.shape[1] > 1 else np.ones(len(up_data)),  # n1c6
                    'up_i0': up_data[:, 2] if up_data.shape[1] > 2 else np.ones(len(up_data)),  # n1c7
                    'down_i1': down_data[:, 1] if down_data.shape[1] > 1 else np.ones(len(down_data)),
                    'down_i0': down_data[:, 2] if down_data.shape[1] > 2 else np.ones(len(down_data)),
                    'metadata': {
                        'up_file': os.path.basename(up_file),
                        'down_file': os.path.basename(down_file),
                        'scan_type': 'separate_files',
                        'up_points': len(up_data),
                        'down_points': len(down_data)
                    }
                }
                
                print("Successfully loaded using direct NumPy method")
                return result
                
            except Exception as e:
                print(f"Direct NumPy loading failed: {e}")
                raise Exception(f"Could not load separate files with NumPy: {e}")
                
        except Exception as e:
            raise Exception(f"Failed to load separate files: {str(e)}")


class HMFProcessor:
    """Data processor with working normalization methods."""
    
    def __init__(self):
        # Normalization methods matching original working code
        self.normalization_methods = {
            'n1c6/n1c7': self._norm_c6_over_c7,
            'n1c7/n1c6': self._norm_c7_over_c6,
            'i1/i0': self._norm_i1_over_i0,
            'i0/i1': self._norm_i0_over_i1,
            'raw': self._norm_raw
        }
        
        self.xmcd_methods = {
            'DOWN - UP': lambda up, down: down - up,
            'UP - DOWN': lambda up, down: up - down,
            '(DOWN - UP) / (DOWN + UP)': lambda up, down: (down - up) / np.maximum(down + up, 1e-10),
            '2 * (UP - DOWN) / (UP + DOWN)': lambda up, down: 2 * (up - down) / np.maximum(up + down, 1e-10)
        }
    
    def process_data(self, raw_data, norm_method='n1c6/n1c7', xmcd_method='DOWN - UP', offset=0.0):
        """Process raw data to normalized XMCD spectra."""
        try:
            # Extract data
            energy = raw_data['energy']
            up_i0 = raw_data['up_i0']
            up_i1 = raw_data['up_i1']
            down_i0 = raw_data['down_i0']
            down_i1 = raw_data['down_i1']
            
            print(f"Processing data: {len(energy)} points, normalization={norm_method}, XMCD={xmcd_method}")
            
            # Apply normalization
            if norm_method == 'n1c6/n1c7':
                # In your system: n1c6 is detector, n1c7 is monitor
                norm_up = self._norm_c6_over_c7(up_i1, up_i0)
                norm_down = self._norm_c6_over_c7(down_i1, down_i0)
            elif norm_method == 'n1c7/n1c6':
                norm_up = self._norm_c7_over_c6(up_i0, up_i1)
                norm_down = self._norm_c7_over_c6(down_i0, down_i1)
            elif norm_method in self.normalization_methods:
                norm_up = self.normalization_methods[norm_method](up_i1, up_i0)
                norm_down = self.normalization_methods[norm_method](down_i1, down_i0)
            else:
                # Default normalization
                print(f"Unknown normalization method '{norm_method}', using n1c6/n1c7")
                norm_up = self._norm_c6_over_c7(up_i1, up_i0)
                norm_down = self._norm_c6_over_c7(down_i1, down_i0)
            
            # Apply offset
            norm_up = norm_up + offset
            norm_down = norm_down + offset
            
            # Calculate XMCD
            if xmcd_method in self.xmcd_methods:
                xmcd = self.xmcd_methods[xmcd_method](norm_up, norm_down)
            else:
                # Default: DOWN - UP
                print(f"Unknown XMCD method '{xmcd_method}', using DOWN - UP")
                xmcd = norm_down - norm_up
            
            # Basic statistics
            stats = {
                'energy_range': (energy.min(), energy.max()),
                'up_range': (norm_up.min(), norm_up.max()),
                'down_range': (norm_down.min(), norm_down.max()),
                'xmcd_range': (xmcd.min(), xmcd.max()),
                'xmcd_max_abs': np.abs(xmcd).max()
            }
            
            result = {
                'energy': energy,
                'norm_up': norm_up,
                'norm_down': norm_down,
                'xmcd': xmcd,
                'raw_data': raw_data,
                'processing': {
                    'normalization': norm_method,
                    'xmcd_method': xmcd_method,
                    'offset': offset
                },
                'statistics': stats
            }
            
            print(f"Processing complete: XMCD range = [{stats['xmcd_range'][0]:.6f}, {stats['xmcd_range'][1]:.6f}]")
            return result
            
        except Exception as e:
            raise Exception(f"Data processing failed: {str(e)}")
    
    def _norm_c6_over_c7(self, c6, c7):
        """Normalize n1c6/n1c7 (detector/monitor)."""
        return c6 / np.maximum(np.abs(c7), 1e-10)
    
    def _norm_c7_over_c6(self, c7, c6):
        """Normalize n1c7/n1c6 (monitor/detector)."""
        return c7 / np.maximum(np.abs(c6), 1e-10)
    
    def _norm_i1_over_i0(self, i1, i0):
        """Normalize i1/i0 with safe division."""
        return i1 / np.maximum(np.abs(i0), 1e-10)
    
    def _norm_i0_over_i1(self, i0, i1):
        """Normalize i0/i1 with safe division."""
        return i0 / np.maximum(np.abs(i1), 1e-10)
    
    def _norm_raw(self, i1, i0):
        """No normalization - return raw i1."""
        return i1


class AnalysisTools:
    """Analysis tools for XMCD data."""
    
    @staticmethod
    def find_peaks_simple(x, y, height_threshold=None, distance=10):
        """Simple peak detection without scipy dependency."""
        if height_threshold is None:
            height_threshold = (y.max() - y.min()) * 0.1
        
        peaks = []
        for i in range(distance, len(y) - distance):
            # Check if this point is a local maximum
            is_peak = True
            for j in range(max(0, i - distance), min(len(y), i + distance + 1)):
                if j != i and y[j] >= y[i]:
                    is_peak = False
                    break
            
            if is_peak and y[i] > height_threshold:
                peaks.append(i)
        
        return np.array(peaks)
    
    @staticmethod
    def find_peaks_advanced(x, y, height_threshold=None, distance=10):
        """Advanced peak detection using scipy if available."""
        if SCIPY_AVAILABLE:
            if height_threshold is None:
                height_threshold = (y.max() - y.min()) * 0.1
            
            peaks, properties = find_peaks(y, height=height_threshold, distance=distance)
            return peaks
        else:
            return AnalysisTools.find_peaks_simple(x, y, height_threshold, distance)


class HMFWidget(QWidget):
    """Main HMF XMCD Viewer widget with working file loading and enhanced features."""
    
    # Custom signals
    statusUpdate = pyqtSignal(str)
    
    def __init__(self, parent=None):
    def _create_analysis_tab(self):
        """Create the analysis tools tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)

        self.find_peaks_btn.setStyleSheet("""
                    QPushButton { 
                        font-weight: bold; 
                        padding: 10px; 
                        background-color: #2196F3; 
                        color: white; 
                        border: none;
                        border-radius: 4px;
                    }
                    QPushButton:hover { background-color: #1976D2; }
                """)
                peak_layout.addWidget(self.find_peaks_btn, 0, 0, 1, 2)

                peak_layout.addWidget(QLabel("Height Threshold:"), 1, 0)
                self.peak_height_spin = QDoubleSpinBox()
                self.peak_height_spin.setRange(0.001, 1.0)
                self.peak_height_spin.setSingleStep(0.01)
                self.peak_height_spin.setDecimals(3)
                self.peak_height_spin.setValue(0.1)
                peak_layout.addWidget(self.peak_height_spin, 1, 1)

                self.clear_peaks_btn = QPushButton("🧹 Clear Peaks")
                peak_layout.addWidget(self.clear_peaks_btn, 2, 0, 1, 2)

                layout.addWidget(peak_group)

                # Statistics
                stats_group = QGroupBox("📊 Statistics")
                stats_group.setStyleSheet("QGroupBox { font-weight: bold; }")
                stats_layout = QVBoxLayout(stats_group)

                self.stats_text = QTextEdit()
                self.stats_text.setMaximumHeight(200)
                self.stats_text.setReadOnly(True)
                stats_layout.addWidget(self.stats_text)

                self.calc_stats_btn = QPushButton("📊 Calculate Statistics")
                stats_layout.addWidget(self.calc_stats_btn)

                layout.addWidget(stats_group)

                layout.addStretch()
                return widget

        return widget

        super(HMFWidget, self).__init__(parent)
        
        self.setWindowTitle("HMF XMCD Viewer - Enhanced with Working File Loading")
        self.setMinimumSize(1400, 900)
        
        # Initialize components
        self.loader = HMFLoader()
        self.processor = HMFProcessor()
        self.analysis_tools = AnalysisTools()
        
        # Data storage
        self.datasets = {}
        self.dataset_counter = 1
        self.plot_curves = {}
        
        # UI state
        self.markers = []
        self.auto_markers = []
        self.marker_counter = 1
        self.marker_mode_enabled = False
        self.coord_tooltip_enabled = True
        
        # Colors for multiple datasets
        self.colors = ['blue', 'red', 'green', 'orange', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']
        
        # Setup UI
        self._setup_ui()
        self._connect_signals()
        self._update_file_inputs()
        
        # Setup plot interactivity with error handling
        QTimer.singleShot(200, self._setup_plot_interactivity)
        
        self._update_status("Enhanced HMF XMCD Viewer with working file loading ready!")
        print("Enhanced HMF XMCD Viewer opened successfully!")
        print("Features available:")
        print("- Working file loading (interleaved and separate files)")
        print("- Multiple dataset overlay")
        print("- Peak detection and analysis")
        print("- Interactive markers")
        print("- Comprehensive export options")
    
    def _setup_ui(self):
        """Setup the main user interface."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(5, 5, 5, 5)
        
        # Create main splitter
        main_splitter = QSplitter(Qt.Horizontal)
        main_splitter.setHandleWidth(8)
        
        # Left panel - controls
        controls_widget = QWidget()
        controls_widget.setMinimumWidth(350)
        controls_widget.setMaximumWidth(700)
        controls_layout = QVBoxLayout(controls_widget)
        
        # Add resize instruction
        resize_label = QLabel("💡 Drag the splitter handle to resize panels")
        resize_label.setStyleSheet("color: #666666; font-style: italic; padding: 8px; background-color: #f0f0f0; border-radius: 4px;")
        controls_layout.addWidget(resize_label)
        
        # Create tabbed interface
        self.tab_widget = QTabWidget()
        
        # Add tabs
        self.tab_widget.addTab(self._create_load_tab(), "📁 Load Data")
        self.tab_widget.addTab(self._create_datasets_tab(), "📊 Datasets")
        self.tab_widget.addTab(self._create_analysis_tab(), "🔬 Analysis")
        self.tab_widget.addTab(self._create_export_tab(), "💾 Export")
        
        controls_layout.addWidget(self.tab_widget)
        
        # Right panel - plot
        try:
            self.plot_window = PlotWindow(self)
            self.plot_window.setGraphTitle("XMCD Analysis - Multiple Datasets")
            self.plot_window.setGraphXLabel("Energy (eV)")
            self.plot_window.setGraphYLabel("Normalized Signal")
        except Exception as e:
            print(f"Warning: Could not setup plot window properly: {e}")
            # Create a simple placeholder if PlotWindow fails
            self.plot_window = QLabel("Plot Window\n(PlotWindow initialization failed)")
            self.plot_window.setAlignment(Qt.AlignCenter)
            self.plot_window.setStyleSheet("background-color: white; border: 1px solid #cccccc;")
        
        # Add panels to splitter
        main_splitter.addWidget(controls_widget)
        main_splitter.addWidget(self.plot_window)
        main_splitter.setSizes([450, 950])  # Initial sizes
        
        main_layout.addWidget(main_splitter)
        
        # Status bar
        self._create_status_bar()
        main_layout.addWidget(self.status_bar)
    
    def _create_status_bar(self):
        """Create status bar with coordinate display."""
        self.status_bar = QFrame()
        self.status_bar.setFrameStyle(QFrame.StyledPanel | QFrame.Sunken)
        self.status_bar.setLineWidth(1)
        self.status_bar.setMaximumHeight(60)
        self.status_bar.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        
        status_layout = QHBoxLayout(self.status_bar)
        status_layout.setContentsMargins(8, 4, 8, 4)
        
        # Left side - general status
        self.status_label = QLabel("Ready - Enhanced HMF XMCD Viewer")
        self.status_label.setStyleSheet("color: #333333; font-size: 14px; font-weight: bold;")
        status_layout.addWidget(self.status_label)
        
        # Spacer
        status_layout.addStretch()
        
        # Right side - coordinate display
        coord_frame = QFrame()
        coord_frame.setFrameStyle(QFrame.StyledPanel | QFrame.Sunken)
        coord_frame.setMinimumHeight(45)
        coord_layout = QHBoxLayout(coord_frame)
        coord_layout.setContentsMargins(12, 6, 12, 6)
        
        self._xPos = QLabel("X: ----")
        self._yPos = QLabel("Y: ----")
        
        # Coordinate display styling
        coord_style = """
            color: #000080; 
            font-family: 'Courier New', 'Consolas', monospace; 
            font-size: 16px; 
            font-weight: bold; 
            padding: 6px 12px;
            background-color: #f8f9fa;
            border: 1px solid #dee2e6;
            border-radius: 4px;
            min-width: 200px;
        """
        
        self._xPos.setStyleSheet(coord_style)
        self._yPos.setStyleSheet(coord_style)
        
        coord_layout.addWidget(self._xPos)
        coord_layout.addWidget(self._yPos)
        
        status_layout.addWidget(coord_frame)
    
    def _create_load_tab(self):
        """Create the data loading tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)
        
        # File loading section
        file_group = QGroupBox("📂 File Loading")
        file_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        file_grid = QGridLayout(file_group)
        file_grid.setSpacing(6)
        
        # Scan mode selection
        file_grid.addWidget(QLabel("Scan Mode:"), 0, 0)
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["A/B Scan (Separate Files)", "Interleaved Scan"])
        self.mode_combo.setToolTip("Choose between separate UP/DOWN files or single interleaved file")
        file_grid.addWidget(self.mode_combo, 0, 1, 1, 2)
        
        # Dataset label
        file_grid.addWidget(QLabel("Dataset Label:"), 1, 0)
        self.dataset_label_edit = QLineEdit()
        self.dataset_label_edit.setPlaceholderText("Enter descriptive name for this dataset...")
        file_grid.addWidget(self.dataset_label_edit, 1, 1, 1, 2)
        
        # File selection for separate files
        file_grid.addWidget(QLabel("UP File:"), 2, 0)
        self.up_file_edit = QLineEdit()
        self.up_file_edit.setPlaceholderText("Select UP polarization file...")
        file_grid.addWidget(self.up_file_edit, 2, 1)
        self.up_browse_btn = QPushButton("Browse...")
        file_grid.addWidget(self.up_browse_btn, 2, 2)
        
        file_grid.addWidget(QLabel("DOWN File:"), 3, 0)
        self.down_file_edit = QLineEdit()
        self.down_file_edit.setPlaceholderText("Select DOWN polarization file...")
        file_grid.addWidget(self.down_file_edit, 3, 1)
        self.down_browse_btn = QPushButton("Browse...")
        file_grid.addWidget(self.down_browse_btn, 3, 2)
        
        # File selection for interleaved
        file_grid.addWidget(QLabel("Interleaved File:"), 4, 0)
        self.interleaved_file_edit = QLineEdit()
        self.interleaved_file_edit.setPlaceholderText("Select interleaved UP/DOWN file...")
        file_grid.addWidget(self.interleaved_file_edit, 4, 1)
        self.interleaved_browse_btn = QPushButton("Browse...")
        file_grid.addWidget(self.interleaved_browse_btn, 4, 2)
        
        layout.addWidget(file_group)
        
        # Processing options section
        process_group = QGroupBox("⚙️ Processing Options")
        process_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        process_grid = QGridLayout(process_group)
        process_grid.setSpacing(6)
        
        process_grid.addWidget(QLabel("Normalization:"), 0, 0)
        self.norm_combo = QComboBox()
        self.norm_combo.addItems(["n1c6/n1c7", "n1c7/n1c6", "i1/i0", "i0/i1", "raw"])
        self.norm_combo.setToolTip("Choose normalization method for absorption spectra")
        process_grid.addWidget(self.norm_combo, 0, 1)
        
        process_grid.addWidget(QLabel("XMCD Method:"), 1, 0)
        self.xmcd_combo = QComboBox()
        self.xmcd_combo.addItems(["DOWN - UP", "UP - DOWN", "(DOWN - UP) / (DOWN + UP)", "2 * (UP - DOWN) / (UP + DOWN)"])
        self.xmcd_combo.setToolTip("Choose XMCD calculation method")
        process_grid.addWidget(self.xmcd_combo, 1, 1)
        
        process_grid.addWidget(QLabel("Offset:"), 2, 0)
        self.offset_spin = QDoubleSpinBox()
        self.offset_spin.setRange(-10.0, 10.0)
        self.offset_spin.setSingleStep(0.001)
        self.offset_spin.setDecimals(6)
        self.offset_spin.setValue(0.0)
        self.offset_spin.setToolTip("Add constant offset to normalized spectra")
        process_grid.addWidget(self.offset_spin, 2, 1)
        
        layout.addWidget(process_group)
        
        # Load button
        self.load_add_btn = QPushButton("🚀 Load & Add Dataset")
        self.load_add_btn.setStyleSheet("""
            QPushButton { 
                font-weight: bold; 
                font-size: 14px;
                padding: 12px; 
                background-color: #4CAF50; 
                color: white; 
                border: none;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        layout.addWidget(self.load_add_btn)
        
        layout.addStretch()
        return widget
    
    def _create_datasets_tab(self):
        """Create the datasets management tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)
        
        # Dataset list
        dataset_group = QGroupBox("📊 Loaded Datasets")
        dataset_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        dataset_layout = QVBoxLayout(dataset_group)
        
        self.dataset_list = QListWidget()
        self.dataset_list.setMaximumHeight(200)
        dataset_layout.addWidget(self.dataset_list)
        
        # Dataset control buttons
        dataset_btn_layout = QHBoxLayout()
        self.remove_dataset_btn = QPushButton("🗑️ Remove")
        self.clear_all_btn = QPushButton("🧹 Clear All")
        self.toggle_visibility_btn = QPushButton("👁️ Toggle")
        
        dataset_btn_layout.addWidget(self.remove_dataset_btn)
        dataset_btn_layout.addWidget(self.clear_all_btn)
        dataset_btn_layout.addWidget(self.toggle_visibility_btn)
        dataset_layout.addLayout(dataset_btn_layout)
        
        layout.addWidget(dataset_group)
        
        # Plot controls
        plot_group = QGroupBox("📈 Plot Controls")
        plot_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        plot_layout = QGridLayout(plot_group)
        
        plot_layout.addWidget(QLabel("Show Curves:"), 0, 0)
        self.show_up_cb = QCheckBox("UP")
        self.show_up_cb.setChecked(True)
        self.show_down_cb = QCheckBox("DOWN")
        self.show_down_cb.setChecked(True)
        self.show_xmcd_cb = QCheckBox("XMCD")
        self.show_xmcd_cb.setChecked(True)
        
        curve_layout = QHBoxLayout()
        curve_layout.addWidget(self.show_up_cb)
        curve_layout.addWidget(self.show_down_cb)
        curve_layout.addWidget(self.show_xmcd_cb)
        plot_layout.addLayout(curve_layout, 0, 1)
        
        plot_layout.addWidget(QLabel("Interactive:"), 1, 0)
        interactive_layout = QHBoxLayout()
        self.marker_mode_cb = QCheckBox("Marker Mode")
        self.coord_display_cb = QCheckBox("Coordinates")
        self.coord_display_cb.setChecked(True)
        interactive_layout.addWidget(self.marker_mode_cb)
        interactive_layout.addWidget(self.coord_display_cb)
        plot_layout.addLayout(interactive_layout, 1, 1)
        
        layout.addWidget(plot_group)
        
        # Marker list
        marker_group = QGroupBox("📍 Marker Points")
        marker_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        marker_layout = QVBoxLayout(marker_group)
        
        self.marker_count_label = QLabel("Markers: 0")
        self.marker_count_label.setStyleSheet("font-weight: bold; color: #2196F3; font-size: 14px;")
        marker_layout.addWidget(self.marker_count_label)
        
        self.marker_list = QListWidget()
        self.marker_list.setMaximumHeight(150)
        marker_layout.addWidget(self.marker_list)
        
        # Marker control buttons
        marker_btn_layout = QHBoxLayout()
        self.clear_markers_btn = QPushButton("🧹 Clear All")
        self.export_markers_btn = QPushButton("💾 Export")
        marker_btn_layout.addWidget(self.clear_markers_btn)
        marker_btn_layout.addWidget(self.export_markers_btn)
        marker_layout.addLayout(marker_btn_layout)
        
        layout.addWidget(marker_group)
        
        layout.addStretch()
        return widget
    
    def _create_analysis_tab(self):
        """Create the analysis tools tab."""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(8)
        
        # Peak detection
        peak_group = QGroupBox("🔍 Peak Detection")
        peak_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        peak_layout = QGridLayout(peak_group)
        
        self.find_peaks_btn = QPushButton("🔍 Find Peaks")
        self.find_peaks_btn.setStyleSheet("""
            QPushButton { 
                font-weight: bold;
