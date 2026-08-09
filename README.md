# Online Retail Analytics Dashboard

This dashboard provides comprehensive analytics and visualization tools for analyzing sales data from an online retail store. Utilizing Streamlit, Pandas, Plotly, and custom query functions, users can gain insights into their sales trends, best-selling products, and overall performance.

### Online demo: https://worumi-dashboard.streamlit.app/ ###

## Features

- **Sales Analytics**:
  - Period Selection: Choose a specific time period (Day, Month, Year) to analyze your sales data.
  - Country Filtering: Filter sales data by country or view general sales across all regions.
  - Metrics Overview: View key metrics such as total sales, average sales per period, quantities sold, and sales per item.

- **Data Visualization**:
  - Interactive Plots: Use interactive bar charts and histograms to visualize your sales data over time.
  - Customizable Charts: Adjust the start and end dates to focus on specific periods of interest.
  - Insightful Dashboards: Gain a clear understanding of your sales trends with comprehensive visualizations.

- **User-Friendly Interface**:
  - Intuitive Navigation: Easily access different analytics sections through an organized menu.
  - Sidebar Filters: Quickly apply filters to customize your data views without navigating away from the main page.

- **Seamless Integration**:
  - Streamlit Framework: Built using Streamlit, the platform offers a dynamic and responsive user experience.
  - Pandas for Data Manipulation: Leverage Pandas' robust data processing capabilities to handle and analyze your sales data efficiently.
  - Plotly for Visualization: Enjoy interactive and visually appealing charts that enhance data comprehension.

## Installation

To set up and run the project, follow these steps:

0. Install Git LFS: https://git-lfs.com/ in order to pull the files correctly.

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Worumi/Dashboard.git
   cd Dashboard
   ```

2. **Install Dependencies**:
   Ensure you have Python installed, then install the required packages 
   
   using uv (recommended):
   ```bash
   uv sync
   ```
   
   using pip:
   ```bash
   pip install streamlit pandas plotly openpyxl
   ```



3. **Process Data (if not already done)**:
   If your data is in an Excel file, process it to a CSV format using the `process_data` function from `query_functions.py`. This step is optional if the processed CSV already exists.
   ```python
   from tools.query_functions import process_data

   process_data("path/to/your/data.xlsx")
   ```

4. **Run the Dashboard**:
   Start the Streamlit app to launch the dashboard in your web browser:
   ```bash
   uv run streamlit run 🏠_Home.py
   ```

## Usage

Once the dashboard is running, you can navigate through different sections:

- **Home**: Provides an overview of the platform and its features.
- **Analytics**: Offers detailed sales analytics with interactive filters and metrics.
- **Plots**: Displays interactive visualizations of your sales data over time.

### Sidebar Filters
The sidebar allows you to filter data by:
- Start Date and End Date
- Period (Day, Month, Year)
- Sales type (General or By Country)
- Country selection (if applicable)

## Contributing

How others can contribute to the project:

1. Fork the repository.
2. Create a new branch: `git checkout -b feature/your-feature`.
3. Commit your changes: `git commit -am 'Add some feature'`.
4. Push to the branch: `git push origin feature/your-feature`.
5. Open a pull request.

## License

[MIT](LICENSE) © Alfredo J. Naranjo S.