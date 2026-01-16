import React, { Component } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Label } from 'recharts';
import CSVDownloadStatistics from './CSVDownloadStatistics';

/**
 * Confluence Dashboard Component that makes up the page to display Confluence manipulated statistics
 * into charts and graphs
 */
class ConfluenceDashboardComponent extends Component {
    constructor(props) {
      super(props);
      this.state = {
        pagesCreated: this.props.pagesCreated,
        pagesUpdated: this.props.pagesUpdated,
        totalContent: this.props.totalContent,
        project: this.props.project,
        startDate: this.props.startDate, // Start date passed in by the user as a Date Object
        endDate: this.props.endDate, // End date passed in by the user as a Date Object
        apiStartDate: this.props.apiStartDate, // Start date as an ISOString used for CSV download API call 
        apiEndDate: this.props.apiEndDate // End date as an ISOString used for CSV download API call
      };
    }

    render() {
      const project = this.state.project;
      const startDate = this.state.startDate.toString().substring(4, 15);
      const endDate = this.state.endDate.toString().substring(4, 15);
      return (
          <>
            <div>
              <h1>{project.project_key} - {project.project_name}</h1>
              <h2>{startDate} - {endDate}</h2>
            </div>
            <h3>Confluence Statistics</h3>
            <div className="line-graphs-container-2">
              <div className="line-graph-item">
                <h3>Pages Created</h3>
                <ResponsiveContainer width="100%" height={300}>
                    <LineChart
                    data={this.state.pagesCreated}
                    margin={{
                        top: 5,
                        right: 60,
                        left: 40,
                        bottom: 10,
                    }}
                    >
                    
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="date" minTickGap={40}>
                      <Label value="Date" offset={-5} position="bottom" />
                    </XAxis>
                    <YAxis allowDecimals={false} >
                      <Label offset={15} dy={55} value="Number of Pages" angle={-90} position="insideLeft" />
                    </YAxis>
                    <Tooltip />
                    <Legend verticalAlign="top" height={35} />
                    <Line name="Created" type="linear" dataKey="value" stroke="#82ca9d" activeDot={{ r: 5 }} dot={false} />
                    </LineChart>
                </ResponsiveContainer>
              </div>
              <div className="line-graph-item">
                <h3>Pages Updated</h3>
                <ResponsiveContainer width="100%" height={300}>
                    <LineChart
                    data={this.state.pagesUpdated}
                    margin={{
                        top: 5,
                        right: 60,
                        left: 40,
                        bottom: 10,
                    }}
                    >
                    
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="date" minTickGap={40}>
                      <Label value="Date" offset={-5} position="bottom" />
                    </XAxis>
                    <YAxis allowDecimals={false} >
                      <Label offset={15} dy={55} value="Number of Pages" angle={-90} position="insideLeft" />
                    </YAxis>
                    <Tooltip />
                    <Legend verticalAlign="top" height={35} />
                    <Line name="Updated" type="linear" dataKey="value" stroke="#FF0000" activeDot={{ r: 5 }} dot={false} />
                    </LineChart>
                </ResponsiveContainer>
              </div>
            </div> 
            <div className="fullview-container">
              <h1>Fullview</h1>
              <h2>{startDate} - {endDate}</h2>
              <h4>Total Pages Created : {this.state.totalContent.total_pages_created} </h4>
              <h4>Total Pages Updated : {this.state.totalContent.total_pages_updated} </h4>
            </div>
            <div className="download-stats-container">
              {/* Component that downloads the raw data from Jira and/or Confluence Statistics and returns a .zip file with all the statistics in separate .csv files */}
              <CSVDownloadStatistics project_id={this.state.project.project_id} startDate={this.state.apiStartDate} endDate={this.state.apiEndDate} isJiraStats="False" isConfluenceStats="True" fileName="confluence_statistics.zip" />
            </div>
          </>
      );
    }
};

export default ConfluenceDashboardComponent;