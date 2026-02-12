import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.font_manager as fm

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Data Visualizer")
        self.root.geometry("1100x750")
        
        # Modern color palette - Deep blues with vibrant accents
        self.colors = {
            'bg_primary': '#0A1929',      # Deep navy background
            'bg_secondary': '#132F4C',     # Lighter navy for cards
            'bg_tertiary': '#1A3A52',      # Even lighter for hover
            'accent': '#3399FF',           # Bright blue accent
            'accent_hover': '#1E88E5',     # Darker blue for hover
            'success': '#00E676',          # Success green
            'text_primary': '#FFFFFF',     # White text
            'text_secondary': '#B0BEC5',   # Gray text
            'border': '#263238',           # Subtle borders
            'error': '#FF5252'             # Error red
        }
        
        self.root.configure(bg=self.colors['bg_primary'])
        
        # Configure style for ttk widgets
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure combobox style
        style.configure('Custom.TCombobox',
                       fieldbackground=self.colors['bg_secondary'],
                       background=self.colors['bg_tertiary'],
                       foreground=self.colors['text_primary'],
                       borderwidth=0,
                       relief='flat')
        
        style.map('Custom.TCombobox',
                 fieldbackground=[('readonly', self.colors['bg_secondary'])],
                 selectbackground=[('readonly', self.colors['accent'])],
                 selectforeground=[('readonly', self.colors['text_primary'])])
        
        # Main container with padding
        main_container = tk.Frame(root, bg=self.colors['bg_primary'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Header section
        header_frame = tk.Frame(main_container, bg=self.colors['bg_primary'])
        header_frame.pack(fill=tk.X, pady=(0, 25))
        
        title_label = tk.Label(header_frame, 
                              text="Weather Data Visualizer",
                              font=("Helvetica Neue", 28, "bold"),
                              fg=self.colors['text_primary'],
                              bg=self.colors['bg_primary'])
        title_label.pack(anchor='w')
        
        subtitle_label = tk.Label(header_frame,
                                 text="Load your CSV file and create beautiful visualizations",
                                 font=("Helvetica Neue", 12),
                                 fg=self.colors['text_secondary'],
                                 bg=self.colors['bg_primary'])
        subtitle_label.pack(anchor='w', pady=(5, 0))
        
        # Control panel - card style
        control_card = tk.Frame(main_container, 
                               bg=self.colors['bg_secondary'],
                               highlightbackground=self.colors['border'],
                               highlightthickness=1)
        control_card.pack(fill=tk.X, pady=(0, 20))
        
        control_inner = tk.Frame(control_card, bg=self.colors['bg_secondary'])
        control_inner.pack(fill=tk.X, padx=25, pady=20)
        
        # File upload section
        upload_section = tk.Frame(control_inner, bg=self.colors['bg_secondary'])
        upload_section.pack(fill=tk.X, pady=(0, 20))
        
        # Status indicator
        self.status_frame = tk.Frame(upload_section, bg=self.colors['bg_secondary'])
        self.status_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        
        self.status_indicator = tk.Canvas(self.status_frame, 
                                         width=12, height=12, 
                                         bg=self.colors['bg_secondary'],
                                         highlightthickness=0)
        self.status_indicator.pack(side=tk.LEFT, padx=(0, 8))
        self.status_indicator.create_oval(2, 2, 10, 10, fill=self.colors['text_secondary'], outline='')
        
        self.status_label = tk.Label(self.status_frame,
                                    text="No file loaded",
                                    font=("Helvetica Neue", 11),
                                    fg=self.colors['text_secondary'],
                                    bg=self.colors['bg_secondary'])
        self.status_label.pack(side=tk.LEFT)
        
        # Large, prominent load button
        self.load_button = self.create_primary_button(upload_section, 
                                                      "📁  Load Weather Data", 
                                                      self.load_data)
        self.load_button.pack(side=tk.LEFT, padx=(0, 15))
        
        # File info label
        self.file_info_label = tk.Label(upload_section,
                                       text="",
                                       font=("Helvetica Neue", 10),
                                       fg=self.colors['text_secondary'],
                                       bg=self.colors['bg_secondary'])
        self.file_info_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Separator line
        separator = tk.Frame(control_inner, height=1, bg=self.colors['border'])
        separator.pack(fill=tk.X, pady=(0, 20))
        
        # Parameters section
        params_section = tk.Frame(control_inner, bg=self.colors['bg_secondary'])
        params_section.pack(fill=tk.X)
        
        # Create 3 columns for parameters
        param1_col = tk.Frame(params_section, bg=self.colors['bg_secondary'])
        param1_col.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))
        
        param2_col = tk.Frame(params_section, bg=self.colors['bg_secondary'])
        param2_col.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))
        
        chart_col = tk.Frame(params_section, bg=self.colors['bg_secondary'])
        chart_col.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Parameter 1
        self.create_param_label(param1_col, "X-AXIS PARAMETER")
        self.param1_var = tk.StringVar()
        self.param1_dropdown = ttk.Combobox(param1_col, 
                                           textvariable=self.param1_var,
                                           state="readonly",
                                           font=("Helvetica Neue", 11),
                                           style='Custom.TCombobox')
        self.param1_dropdown.pack(fill=tk.X, pady=(8, 0))
        
        # Parameter 2
        self.create_param_label(param2_col, "Y-AXIS PARAMETER")
        self.param2_var = tk.StringVar()
        self.param2_dropdown = ttk.Combobox(param2_col,
                                           textvariable=self.param2_var,
                                           state="readonly",
                                           font=("Helvetica Neue", 11),
                                           style='Custom.TCombobox')
        self.param2_dropdown.pack(fill=tk.X, pady=(8, 0))
        
        # Chart type
        self.create_param_label(chart_col, "CHART TYPE")
        self.chart_type_var = tk.StringVar(value="Line Chart")
        chart_types = ["Line Chart", "Scatter Plot", "Bar Chart", "Area Chart", "Line + Scatter"]
        self.chart_dropdown = ttk.Combobox(chart_col,
                                          textvariable=self.chart_type_var,
                                          values=chart_types,
                                          state="readonly",
                                          font=("Helvetica Neue", 11),
                                          style='Custom.TCombobox')
        self.chart_dropdown.pack(fill=tk.X, pady=(8, 0))
        
        # Plot button section
        plot_section = tk.Frame(control_inner, bg=self.colors['bg_secondary'])
        plot_section.pack(fill=tk.X, pady=(20, 0))
        
        self.plot_button = self.create_secondary_button(plot_section,
                                                        "📊  Generate Visualization",
                                                        self.plot_data)
        self.plot_button.pack(side=tk.RIGHT)
        
        # Visualization area - card style
        viz_card = tk.Frame(main_container,
                           bg=self.colors['bg_secondary'],
                           highlightbackground=self.colors['border'],
                           highlightthickness=1)
        viz_card.pack(fill=tk.BOTH, expand=True)
        
        # Canvas for matplotlib
        self.canvas_frame = tk.Frame(viz_card, bg=self.colors['bg_secondary'])
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Placeholder when no data
        self.placeholder_frame = tk.Frame(self.canvas_frame, bg=self.colors['bg_secondary'])
        self.placeholder_frame.pack(fill=tk.BOTH, expand=True)
        
        placeholder_label = tk.Label(self.placeholder_frame,
                                    text="📈",
                                    font=("Helvetica Neue", 72),
                                    fg=self.colors['text_secondary'],
                                    bg=self.colors['bg_secondary'])
        placeholder_label.pack(expand=True, pady=(50, 10))
        
        placeholder_text = tk.Label(self.placeholder_frame,
                                   text="Load data to begin",
                                   font=("Helvetica Neue", 16),
                                   fg=self.colors['text_secondary'],
                                   bg=self.colors['bg_secondary'])
        placeholder_text.pack(expand=True)
        
        self.df = None
        self.canvas = None
        
    def create_param_label(self, parent, text):
        label = tk.Label(parent,
                        text=text,
                        font=("Helvetica Neue", 9, "bold"),
                        fg=self.colors['text_secondary'],
                        bg=self.colors['bg_secondary'],
                        anchor='w')
        label.pack(fill=tk.X)
        
    def create_primary_button(self, parent, text, command):
        button = tk.Button(parent,
                          text=text,
                          command=command,
                          font=("Helvetica Neue", 12, "bold"),
                          bg=self.colors['accent'],
                          fg=self.colors['text_primary'],
                          activebackground=self.colors['accent_hover'],
                          activeforeground=self.colors['text_primary'],
                          relief='flat',
                          cursor='hand2',
                          padx=30,
                          pady=12,
                          borderwidth=0)
        
        button.bind("<Enter>", lambda e: button.config(bg=self.colors['accent_hover']))
        button.bind("<Leave>", lambda e: button.config(bg=self.colors['accent']))
        
        return button
    
    def create_secondary_button(self, parent, text, command):
        button = tk.Button(parent,
                          text=text,
                          command=command,
                          font=("Helvetica Neue", 11, "bold"),
                          bg=self.colors['bg_tertiary'],
                          fg=self.colors['text_primary'],
                          activebackground=self.colors['accent'],
                          activeforeground=self.colors['text_primary'],
                          relief='flat',
                          cursor='hand2',
                          padx=25,
                          pady=10,
                          borderwidth=0)
        
        button.bind("<Enter>", lambda e: button.config(bg=self.colors['accent']))
        button.bind("<Leave>", lambda e: button.config(bg=self.colors['bg_tertiary']))
        
        return button

    def update_status(self, status_type, message):
        """Update the status indicator and message"""
        colors = {
            'success': self.colors['success'],
            'warning': '#FFA726',
            'error': self.colors['error'],
            'idle': self.colors['text_secondary']
        }
        
        self.status_indicator.delete('all')
        self.status_indicator.create_oval(2, 2, 10, 10, 
                                         fill=colors.get(status_type, colors['idle']), 
                                         outline='')
        self.status_label.config(text=message, fg=colors.get(status_type, colors['idle']))

    def load_data(self):
        file_path = filedialog.askopenfilename(
            title="Select Weather Data CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if file_path:
            try:
                # Load the CSV file
                self.df = pd.read_csv(file_path)
                
                if len(self.df.columns) < 2:
                    self.update_status('error', 'Error: Not enough columns')
                    messagebox.showerror("Error", "CSV must have at least 2 columns!")
                    return

                # Convert only numeric columns to float, skip non-numeric ones
                for col in self.df.columns:
                    try:
                        test_convert = pd.to_numeric(self.df[col], errors='coerce')
                        if test_convert.notna().sum() / len(self.df) > 0.8:
                            self.df[col] = test_convert
                    except:
                        pass

                # Get list of ALL columns (both numeric and non-numeric) for X-axis
                all_columns = list(self.df.columns)
                
                # Get list of numeric columns for Y-axis (can only average numeric data)
                numeric_columns = self.df.select_dtypes(include=['float64', 'int64']).columns.tolist()
                
                if len(numeric_columns) < 1:
                    self.update_status('warning', 'No numeric columns found')
                    messagebox.showwarning("Warning", 
                        f"No numeric columns found for Y-axis plotting.")
                    return
                
                # Update dropdowns
                # X-axis can be ANY column (for grouping by location, date, etc.)
                self.param1_dropdown['values'] = all_columns
                # Y-axis should be numeric (for averaging)
                self.param2_dropdown['values'] = numeric_columns
                
                # Set default selections
                if len(all_columns) >= 1 and len(numeric_columns) >= 1:
                    self.param1_var.set(all_columns[0])
                    self.param2_var.set(numeric_columns[0])
                
                # Update status
                self.update_status('success', f'✓ Data loaded - {len(self.df)} rows')
                
                # Update file info
                filename = file_path.split('/')[-1]
                self.file_info_label.config(
                    text=f"📄 {filename} • {len(self.df):,} rows • {len(numeric_columns)} numeric columns"
                )
                
                # Show success message
                messagebox.showinfo("Success", 
                    f"✓ Data loaded successfully!\n\n"
                    f"Total rows: {len(self.df):,}\n"
                    f"Total columns: {len(self.df.columns)}\n"
                    f"Numeric columns: {len(numeric_columns)}")
                    
            except Exception as e:
                self.update_status('error', 'Failed to load data')
                messagebox.showerror("Error", f"Failed to load data:\n{str(e)}")

    def plot_data(self):
        if self.df is None:
            self.update_status('warning', 'No data loaded')
            messagebox.showwarning("Warning", "Please load data first!")
            return

        param1 = self.param1_var.get()
        param2 = self.param2_var.get()
        
        if not param1 or not param2:
            messagebox.showwarning("Warning", "Please select both parameters!")
            return

        if param1 not in self.df.columns or param2 not in self.df.columns:
            messagebox.showerror("Error", "Selected parameters not found in data!")
            return

        # Hide placeholder
        self.placeholder_frame.pack_forget()
        
        # Clear previous plot
        for widget in self.canvas_frame.winfo_children():
            widget.destroy()

        # Create figure with dark theme
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(10, 5.5))
        fig.patch.set_facecolor(self.colors['bg_secondary'])
        ax.set_facecolor('#0d1b2a')
        
        # Check if we need to aggregate data (large dataset or categorical X-axis)
        param1_is_numeric = self.df[param1].dtype in ['float64', 'int64']
        total_rows = len(self.df)
        
        # If dataset is large (>200 rows) OR X-axis is categorical, aggregate the data
        if total_rows > 200 or not param1_is_numeric:
            # Group by X-axis parameter and calculate mean for Y-axis
            plot_df = self.df[[param1, param2]].dropna()
            
            if len(plot_df) == 0:
                messagebox.showerror("Error", "No valid data to plot after removing NaN values!")
                plt.close(fig)
                return
            
            # Aggregate: calculate average Y values for each unique X value
            aggregated = plot_df.groupby(param1)[param2].agg(['mean', 'count']).reset_index()
            aggregated.columns = [param1, param2, 'count']
            
            x_data = aggregated[param1]
            y_data = aggregated[param2]
            data_info = f"Averaged from {total_rows:,} rows → {len(aggregated)} groups"
            
            # For categorical data, we need to use indices
            if not param1_is_numeric:
                x_positions = range(len(x_data))
                use_categorical = True
            else:
                x_positions = x_data
                use_categorical = False
        else:
            # Use original data for small datasets
            plot_df = self.df[[param1, param2]].dropna()
            
            if len(plot_df) == 0:
                messagebox.showerror("Error", "No valid data to plot after removing NaN values!")
                plt.close(fig)
                return
            
            x_data = plot_df[param1]
            y_data = plot_df[param2]
            x_positions = x_data
            data_info = f"{len(plot_df):,} data points"
            use_categorical = not param1_is_numeric
        
        chart_type = self.chart_type_var.get()
        
        # Color schemes for different chart types
        colors_map = {
            "Line Chart": '#3399FF',
            "Scatter Plot": '#00E676',
            "Bar Chart": '#FF6B6B',
            "Area Chart": '#9C27B0',
            "Line + Scatter": '#3399FF'
        }
        
        primary_color = colors_map.get(chart_type, '#3399FF')
        
        try:
            if chart_type == "Line Chart":
                if use_categorical:
                    ax.plot(x_positions, y_data, marker='o', linestyle='-', 
                           color=primary_color, linewidth=2.5, markersize=5, 
                           alpha=0.9, markeredgewidth=0)
                else:
                    ax.plot(x_data, y_data, marker='o', linestyle='-', 
                           color=primary_color, linewidth=2.5, markersize=5, 
                           alpha=0.9, markeredgewidth=0)
                
            elif chart_type == "Scatter Plot":
                if use_categorical:
                    ax.scatter(x_positions, y_data, color=primary_color, s=60, 
                              alpha=0.7, edgecolors='white', linewidth=0.5)
                else:
                    ax.scatter(x_data, y_data, color=primary_color, s=60, 
                              alpha=0.7, edgecolors='white', linewidth=0.5)
                
            elif chart_type == "Bar Chart":
                if use_categorical:
                    ax.bar(x_positions, y_data, color=primary_color, 
                          alpha=0.8, edgecolor='none')
                else:
                    ax.bar(range(len(x_data)), y_data, color=primary_color, 
                          alpha=0.8, edgecolor='none')
                    x_positions = range(len(x_data))
                    use_categorical = True
                
            elif chart_type == "Area Chart":
                if use_categorical:
                    ax.fill_between(x_positions, y_data, 
                                   alpha=0.3, color=primary_color)
                    ax.plot(x_positions, y_data, 
                           color=primary_color, linewidth=2.5)
                else:
                    ax.fill_between(range(len(x_data)), y_data, 
                                   alpha=0.3, color=primary_color)
                    ax.plot(range(len(x_data)), y_data, 
                           color=primary_color, linewidth=2.5)
                
            elif chart_type == "Line + Scatter":
                if use_categorical:
                    ax.plot(x_positions, y_data, linestyle='-', 
                           color=primary_color, linewidth=2.5, alpha=0.6)
                    ax.scatter(x_positions, y_data, color='#00E676', s=60, 
                              zorder=5, edgecolors='white', linewidth=0.5)
                else:
                    ax.plot(x_data, y_data, linestyle='-', 
                           color=primary_color, linewidth=2.5, alpha=0.6)
                    ax.scatter(x_data, y_data, color='#00E676', s=60, 
                              zorder=5, edgecolors='white', linewidth=0.5)
            
            # Handle X-axis labels for categorical data
            if use_categorical:
                if isinstance(x_positions, range):
                    ax.set_xticks(list(x_positions))
                else:
                    ax.set_xticks(x_positions)
                
                # Show labels with proper spacing
                labels = [str(x) for x in x_data]
                if len(labels) > 15:
                    # Show every nth label to avoid crowding
                    step = len(labels) // 15
                    display_labels = [labels[i] if i % step == 0 else '' for i in range(len(labels))]
                    ax.set_xticklabels(display_labels, rotation=45, ha='right', fontsize=8)
                else:
                    ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=9)
            
            # Title with aggregation info if applicable
            title = f"{param2} vs {param1}"
            if total_rows > 200 or not param1_is_numeric:
                title += f" (Averaged)"
            
            ax.set_title(title, 
                        fontsize=16, fontweight='600', 
                        color='white', pad=20, family='sans-serif')
            ax.set_xlabel(param1, fontsize=12, fontweight='500', 
                         color='#B0BEC5', labelpad=10)
            ax.set_ylabel(f"{param2} (Average)" if (total_rows > 200 or not param1_is_numeric) else param2, 
                         fontsize=12, fontweight='500', 
                         color='#B0BEC5', labelpad=10)
            
            # Grid styling
            ax.grid(True, alpha=0.15, linestyle='-', linewidth=0.5, color='white')
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['left'].set_color('#263238')
            ax.spines['bottom'].set_color('#263238')
            
            # Tick styling
            ax.tick_params(colors='#B0BEC5', labelsize=9)
            
            # Add data info
            ax.text(0.98, 0.02, data_info, 
                   transform=ax.transAxes, fontsize=9,
                   color='#546E7A', ha='right', va='bottom')
            
            plt.tight_layout()

            # Embed plot in tkinter
            self.canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
            self.canvas.draw()
            self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create plot:\n{str(e)}")
            plt.close(fig)


# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()