import React, { Component } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Label, Cell } from 'recharts';
import CSVDownloadStatistics from './CSVDownloadStatistics';

const BACKLOG_COLORS = ['#FF0000', '#0088FE', '#00823C', '#FF8042'];
const MOVED_OUT_COLORS = ['#82ca9d', '#FF0000', '#FF8042'];

const RADIAN = Math.PI / 180;

// Custom label for the pie charts to display the percentages
const renderCustomizedLabel = ({ cx, cy, midAngle, innerRadius, outerRadius, percent, index }) => {
  const radius = innerRadius + (outerRadius - innerRadius) * 0.5;
  const x = cx + radius * Math.cos(-midAngle * RADIAN);
  const y = cy + radius * Math.sin(-midAngle * RADIAN);

  if (percent !== 0) {
    if (percent === 1) {
      return (
        <text x={x + 10} y={y} fill="white" textAnchor={x > cx ? 'start' : 'end'} dominantBaseline="central">
          {`${(percent * 100).toFixed(0)}%`}
        </text>
      );
    }
    else {
      return (
        <text x={x} y={y} fill="white" textAnchor={x > cx ? 'start' : 'end'} dominantBaseline="central">
          {`${(percent * 100).toFixed(0)}%`}
        </text>
      );
    }
  }
  
};

/**
 * Jira and Confluence Dashboard Component that makes up the page to display Jira and Confluence manipulated statistics
 * into charts and graphs
 */
class JCDashboardComponent extends Component {
    constructor(props) {
      super(props);
      this.state = {
        completedIssues: this.props.issuesCompSuccessfully,
        issuesMovedBack: this.props.issuesMovedBack,
        issuesOutOfBacklog: this.props.issuesOutOfBacklog,
        issuesMovedIntoBacklog: this.props.issuesMovedIntoBacklog,
        issuesInBacklog: this.props.issuesInBacklog,
        fullview: this.props.fullview,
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
      
      // Fullview of Issues Moved Out of Backlog as an array of objects used for the pie chart
      const fullView_out_of_backlog = [
        {
          name: "Bugs", 
          value: this.state.fullview.issues_out_of_backlog.bugs
        },
        {
          name: "Tasks", 
          value: this.state.fullview.issues_out_of_backlog.tasks
        },
        {
          name: "Stories", 
          value: this.state.fullview.issues_out_of_backlog.story
        },
        {
          name: "Other", 
          value: this.state.fullview.issues_out_of_backlog.other
        }
      ]

      // Fullview of Issues Moved Into Backlog as an array of objects used for the pie chart
      const fullView_moved_into_backlog = [
        {
          name: "Bugs", 
          value: this.state.fullview.issues_in_backlog.bugs
        },
        {
          name: "Tasks", 
          value: this.state.fullview.issues_in_backlog.tasks
        },
        {
          name: "Stories", 
          value: this.state.fullview.issues_in_backlog.story
        },
        {
          name: "Other", 
          value: this.state.fullview.issues_in_backlog.other
        }
      ]

      // Fullview of Issues Moved Back as an array of objects used for the pie chart
      const fullView_issues_moved_back = [
        {
          name: "Misunderstood",
          value: this.state.fullview.issues_moved_back.misunderstood
        },
        {
          name: "Implemented Incorrectly", 
          value: this.state.fullview.issues_moved_back.implementation_failure
        },
        {
          name: "Other", 
          value: this.state.fullview.issues_moved_back.other
        }
      ]

      return (
          <>
            <div>
              <h1>{project.project_key} - {project.project_name}</h1>
              <h2>{startDate} - {endDate}</h2>
            </div>

            <h3>Jira Statistics</h3>
            <div className="line-graphs-container-1">
              <div className="line-graph-item">
                <h3>Issues Completed</h3>
                <ResponsiveContainer width="100%" height={300} >
                    <LineChart
                    data={this.state.completedIssues}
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
                      <Label offset={15} dy={55} value="Number of Issues" angle={-90} position="insideLeft" />
                    </YAxis>
                    <Tooltip />
                    <Legend verticalAlign="top" align="center" height={35} />
                    <Line name="Issues Completed" type="linear" dataKey="value" stroke="#00823c" activeDot={{ r: 5 }} dot={false} />
                    </LineChart>
                </ResponsiveContainer>
              </div>
              <div className="line-graph-item">
                <h3>Issues Moved into Backlog</h3>
                <ResponsiveContainer width="100%" height={300}>
                    <LineChart
                    data={this.state.issuesMovedIntoBacklog}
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
                      <Label offset={15} dy={55} value="Number of Issues" angle={-90} position="insideLeft" />
                    </YAxis>
                    <Tooltip />
                    <Legend verticalAlign="top" height={35} />
                    <Line name="Bugs" type="linear" dataKey="bugs" stroke="#FF0000" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Tasks" type="linear" dataKey="tasks" stroke="#0088FE" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Stories" type="linear" dataKey="story" stroke="#00823C" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Other" type="linear" dataKey="other" stroke="#FF8042" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Total" type="linear" dataKey="total" stroke="#8B11C1" strokeWidth={3} activeDot={{ r: 5 }} dot={false} />
                    </LineChart>
                </ResponsiveContainer>
              </div>
              <div className="line-graph-item">
                <h3>Issues Moved Out of Backlog</h3>
                <ResponsiveContainer width="100%" height={300}>
                    <LineChart
                    data={this.state.issuesOutOfBacklog}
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
                      <Label offset={15} dy={55} value="Number of Issues" angle={-90} position="insideLeft" />
                    </YAxis>
                    <Tooltip />
                    <Legend verticalAlign="top" height={35} />
                    <Line name="Bugs" type="linear" dataKey="bugs" stroke="#FF0000" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Tasks" type="linear" dataKey="tasks" stroke="#0088FE" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Stories" type="linear" dataKey="story" stroke="#00823C" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Other" type="linear" dataKey="other" stroke="#FF8042" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Total" type="linear" dataKey="total" stroke="#8B11C1" strokeWidth={3} activeDot={{ r: 5 }} dot={false} />
                    </LineChart>
                </ResponsiveContainer>
              </div>
            </div>
            <div className="line-graphs-container-2">
              <div className="line-graph-item">
                <h3>Issues Moved Back</h3>
                <ResponsiveContainer width="100%" height={300}>
                    <LineChart
                    data={this.state.issuesMovedBack}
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
                      <Label offset={15} dy={55} value="Number of Issues" angle={-90} position="insideLeft" />
                    </YAxis>
                    <Tooltip />
                    <Legend verticalAlign="top" height={35} />
                    <Line name="Misunderstood" type="linear" dataKey="misunderstood" stroke="#82ca9d" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Implemented Incorrectly" type="linear" dataKey="implementation_failure" stroke="#FF0000" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Other" type="linear" dataKey="other" stroke="#FF8042" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Total" type="linear" dataKey="total" stroke="#8B11C1" strokeWidth={3} activeDot={{ r: 5 }} dot={false} />
                    </LineChart>
                </ResponsiveContainer>
              </div>
              <div className="line-graph-item">
                <h3>Issues In Backlog</h3>
                <ResponsiveContainer width="100%" height={300}>
                    <LineChart
                    data={this.state.issuesInBacklog}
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
                      <Label offset={15} dy={55} value="Number of Issues" angle={-90} position="insideLeft" />
                    </YAxis>
                    <Tooltip />
                    <Legend verticalAlign="top" height={35} />
                    <Line name="Bugs" type="linear" dataKey="bugs" stroke="#FF0000" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Tasks" type="linear" dataKey="tasks" stroke="#0088FE" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Stories" type="linear" dataKey="story" stroke="#00823C" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Other" type="linear" dataKey="other" stroke="#FF8042" activeDot={{ r: 5 }} dot={false} />
                    <Line name="Total" type="linear" dataKey="total" stroke="#8B11C1" strokeWidth={3} activeDot={{ r: 5 }} dot={false} />
                    </LineChart>
                </ResponsiveContainer>
              </div>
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
              <h3>Confluence Statistics</h3>
              <h4>Total Pages Created : {this.state.totalContent.total_pages_created} </h4>
              <h4>Total Pages Updated : {this.state.totalContent.total_pages_updated} </h4>
              <h3>Jira Statistics</h3>
              <h4>Total Issues : {this.state.fullview.total_issues} </h4>
              <h4>Total Issues Successfully Completed : {this.state.fullview.issues_completed_successfully} </h4>
              <h4>Average Days Issue Overdue: {this.state.fullview.average_days_task_overdue} </h4>
              <div className="pie-charts-container">
                <div className="pie-charts-item">
                  <h3>Issues Moved Back</h3>
                  <ResponsiveContainer width="100%" height={300}>
                    <PieChart>
                      <Legend layout="horizontal" verticalAlign="top" align="center" />
                      <Pie
                        dataKey="value"
                        isAnimationActive={false}
                        data={fullView_issues_moved_back}
                        cx="50%"
                        cy="50%"
                        outerRadius={80}
                        fill="#8884d8"
                        label={renderCustomizedLabel}
                        labelLine={false}
                      >
                        {fullView_issues_moved_back.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={MOVED_OUT_COLORS[index % MOVED_OUT_COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
                <div className="pie-charts-item">
                  <h3>Issues Moved Out of Backlog</h3>
                  <ResponsiveContainer width="100%" height={300}>
                    <PieChart>
                      <Legend layout="horizontal" verticalAlign="top" align="center" />
                      <Pie
                        dataKey="value"
                        isAnimationActive={false}
                        data={fullView_out_of_backlog}
                        cx="50%"
                        cy="50%"
                        outerRadius={80}
                        fill="#8884d8"
                        label={renderCustomizedLabel}
                        labelLine={false}
                      >
                        {fullView_out_of_backlog.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={BACKLOG_COLORS[index % BACKLOG_COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
                <div className="pie-charts-item">
                  <h3>Issues Moved into Backlog</h3>
                  <ResponsiveContainer width="100%" height={300}>
                    <PieChart>
                      <Legend layout="horizontal" verticalAlign="top" align="center" />
                      <Pie
                        dataKey="value"
                        isAnimationActive={false}
                        data={fullView_moved_into_backlog}
                        cx="50%"
                        cy="50%"
                        outerRadius={80}
                        fill="#8884d8"
                        label={renderCustomizedLabel}
                        labelLine={false}
                      >
                        {fullView_moved_into_backlog.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={BACKLOG_COLORS[index % BACKLOG_COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip />
                    </PieChart>
                  </ResponsiveContainer>
                </div>
              </div>
            </div>
            <div className="download-stats-container">
              {/* Component that downloads the raw data from Jira and/or Confluence Statistics and returns a .zip file with all the statistics in separate .csv files */}
              <CSVDownloadStatistics project_id={this.state.project.project_id} startDate={this.state.apiStartDate} endDate={this.state.apiEndDate} isJiraStats="True" isConfluenceStats="True" fileName="jira_confluence_statistics.zip" />
            </div>
          </>
      );
    }
};

export default JCDashboardComponent;