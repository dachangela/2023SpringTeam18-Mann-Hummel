import { useState, useEffect } from 'react';
import { useLocation } from "react-router-dom";
import JiraDashboardComponent from '../components/JiraDashboardComponent';
import JCDashboardComponent from '../components/JCDashboardComponent';
import ConfluenceDashboardComponent from '../components/ConfluenceDashboardComponent';
import LoadingSpinner from '../components/LoadingSpinner';
import NavBar from '../components/NavBar';
import '../css/ReportDashboard.css';

// We will use this to handle any errors for the fetched data
/*const handleError = (res) => {
  if(!res.ok) {
    if(res.status == 401) {
      localStorage.removeItem('user');
      throw new Error("Unauthenticated, Please Try Again");
    }
    else {
      throw new Error(res.json().error)
    }
  }
  return res;
};*/

/**
 * Dashboard function which checks the click states of the Jira and Confluence
 * buttons and renders respective pages for the Report Dashboard. 
 * Options: Jira, Confluence, Jira & Confluence
 */
const ReportDashboard = () => {
    const location = useLocation();
    const project = location.state.project;
    const startDate = location.state.startDate;
    const endDate = location.state.endDate;
    const JiraClicked = location.state.JiraClicked;
    const ConfluenceClicked = location.state.ConfluenceClicked;

    // Converts the given date to an ISOString without the timezone effect
    function isoDateWithoutTimeZone(date) {
      if (date == null) return date;
      var timestamp = date.getTime() - date.getTimezoneOffset() * 60000;
      var correctDate = new Date(timestamp);
      return correctDate.toISOString();
    }
    
    const apiStartDate = isoDateWithoutTimeZone(startDate);
    const apiEndDate = isoDateWithoutTimeZone(endDate);

    const [issuesCompSuccessfully, setIssuesCompSuccessfully] = useState([]);
    const [issuesMovedBack, setIssuesMovedBack] = useState([]);
    const [issuesOutOfBacklog, setIssuesOutOfBacklog] = useState([]);
    const [issuesMovedIntoBacklog, setIssuesMovedIntoBacklog] = useState([]);
    const [issuesInBacklog, setIssuesInBacklog] = useState([]);
    const [fullview, setFullview] = useState([]);
    const [fetchedJiraData, setFetchedJiraData] = useState(false);

    const [pagesCreated, setPagesCreated] = useState([]);
    const [pagesUpdated, setPagesUpdated] = useState([]);
    const [totalContent, setTotalContent] = useState([]);
    const [fetchedConfluenceData, setFetchedConfluenceData] = useState(false);

    const [fetchedJCData, setFetchedJCData] = useState(false);

    const jiraURL = "http://localhost:8080/api/jira/statistics/".concat(project.project_id).concat("?");
    const confluenceURL = "http://localhost:8080/api/confluence/statistics/".concat(project.project_id).concat("?");
    useEffect(() => {
      const fetchData = async () => {
        setTimeout(async () => {
          if (JiraClicked && ConfluenceClicked) {
            //console.log("fetching Jira and Confluence data...");

            const [jiraResponse, confluenceResponse] = await Promise.all([
              fetch(jiraURL + new URLSearchParams({
                start_date: apiStartDate,
                end_date: apiEndDate
              })),
              fetch(confluenceURL + new URLSearchParams({
                start_date: apiStartDate,
                end_date: apiEndDate
              }))
            ]);

            const jiraResult = await jiraResponse.json();
            const confluenceResult = await confluenceResponse.json();

            setIssuesCompSuccessfully(jiraResult.issues_completed_successfully);
            setIssuesMovedBack(jiraResult.issues_moved_back);
            setIssuesOutOfBacklog(jiraResult.issues_out_of_backlog);
            setIssuesMovedIntoBacklog(jiraResult.issues_in_backlog);
            setIssuesInBacklog(jiraResult.overall_backlog_issues);
            setFullview(jiraResult.fullview);
            
            setPagesCreated(confluenceResult.pages_created);
            setPagesUpdated(confluenceResult.pages_updated);
            setTotalContent(confluenceResult.total_content_generated);

            setFetchedJCData(true);
          } 
          else if (JiraClicked) {
            //console.log("fetching Jira data...");

            const jiraResult = await fetch(jiraURL + new URLSearchParams({
              start_date: apiStartDate,
              end_date: apiEndDate
            }))
            .then(response => response.json());

            setIssuesCompSuccessfully(jiraResult.issues_completed_successfully);
            setIssuesMovedBack(jiraResult.issues_moved_back);
            setIssuesOutOfBacklog(jiraResult.issues_out_of_backlog);
            setIssuesMovedIntoBacklog(jiraResult.issues_in_backlog);
            setIssuesInBacklog(jiraResult.overall_backlog_issues);
            setFullview(jiraResult.fullview);

            setFetchedJiraData(true);
          }
          else if (ConfluenceClicked) {
            //console.log("fetching Confluence data...");

            const confluenceResult = await fetch(confluenceURL + new URLSearchParams({
              start_date: apiStartDate,
              end_date: apiEndDate
            }))
            .then(response => response.json());
            
            setPagesCreated(confluenceResult.pages_created);
            setPagesUpdated(confluenceResult.pages_updated);
            setTotalContent(confluenceResult.total_content_generated);
            
            setFetchedConfluenceData(true);
          }
        }, 1500);
          
      };

      fetchData();

    }, []);

    //* logic to render in Jira and Confluence pages */
    if (fetchedJCData) { // if both Jira and Confluence option is selected
      return (
        <>
        <NavBar />
        <div className="rd-page">
          <JCDashboardComponent project={project} startDate={startDate} endDate={endDate} apiStartDate={apiStartDate} apiEndDate={apiEndDate} issuesCompSuccessfully={issuesCompSuccessfully} issuesMovedBack={issuesMovedBack} issuesOutOfBacklog={issuesOutOfBacklog} issuesMovedIntoBacklog={issuesMovedIntoBacklog} issuesInBacklog={issuesInBacklog} fullview={fullview} pagesCreated={pagesCreated} pagesUpdated={pagesUpdated} totalContent={totalContent} />
        </div>
        </>
        
      )
    } 
    else if (fetchedJiraData) { // if Jira option is selected
        return (
          <>
          <NavBar />
          <div className="rd-page">
            <JiraDashboardComponent project={project} startDate={startDate} endDate={endDate} apiStartDate={apiStartDate} apiEndDate={apiEndDate} issuesCompSuccessfully={issuesCompSuccessfully} issuesMovedBack={issuesMovedBack} issuesOutOfBacklog={issuesOutOfBacklog} issuesMovedIntoBacklog={issuesMovedIntoBacklog} issuesInBacklog={issuesInBacklog} fullview={fullview} />
          </div>
          </>
        )
    } 
    else if (fetchedConfluenceData) { // if Confluence option is selected
        return (
          <>
          <NavBar />
          <div className="rd-page">
            <ConfluenceDashboardComponent project={project} startDate={startDate} endDate={endDate} apiStartDate={apiStartDate} apiEndDate={apiEndDate} pagesCreated={pagesCreated} pagesUpdated={pagesUpdated} totalContent={totalContent} />
          </div>
          </>
        )
    }
    else { // If page is still being rendered, load LoadingSpinner component
      return (
        <>
        <LoadingSpinner />
        </>
      )
    }
    
}

export default ReportDashboard;