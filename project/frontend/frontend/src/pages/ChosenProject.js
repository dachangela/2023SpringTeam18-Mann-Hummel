import React, { useState, useEffect } from 'react';
import { Link, useLocation } from "react-router-dom";
import DatePicker from "react-datepicker";
import ConditionalTextDisplay from '../components/ConditionalTextDisplay';
import NavBar from '../components/NavBar';
import '../css/ChosenProject.css';
import "../../node_modules/bootstrap/dist/css/bootstrap.css";
import "../../node_modules/react-datepicker/dist/react-datepicker.css";

  /**
   * Renders in the seleced project from the home page and gives options to
   * generate Jira and Confluence statistics with date parameters.
   */
  const ChosenProject = () => {
    
    const [JiraClicked, setJiraClicked] = useState(false);
    const [ConfluenceClicked, setConfluenceClicked] = useState(false);

    const location = useLocation();
    //console.log(location);
    const project = location.state.project;
    //console.log(project);
    //console.log(project.date_created);

    const [startDate, setStartDate] = useState(new Date(project.date_created));
    const [endDate, setEndDate] = useState(new Date());

    useEffect(() => {
      if (location.state && location.state.project) {
        setStartDate(new Date(location.state.project.date_created));
      }
    }, [location.state]);

    return (
      <>
      <NavBar />
      <div className="title-project">
            Current Project: {project.project_key} - {project.project_name}
      </div>
      <div className="cp-project-select-menu">
        <div className="cp-JC-buttons">
          <div className="flex-container-buttons">
            {/* Jira button: cp-Jira-button */}
            <button
            onClick={ () => {
              //console.log("Jira Button Clicked!");
              JiraClicked ? setJiraClicked(false) : setJiraClicked(true);
            }}
            className={JiraClicked ? "JiraClicked" : "cp-Jira-button"}
            >

            Jira
            </button>

            {/* Confluence button: cp-Confluence-button */}
            <button
            onClick={ () => {
              //console.log("Confluence Button Clicked!");
              ConfluenceClicked ? setConfluenceClicked(false) : setConfluenceClicked(true);
            }}
            className={ConfluenceClicked ? "ConfluenceClicked" : "cp-Confluence-button"}
            >
              Confluence
            </button>
          </div>
        </div>
      </div>

      <div className="flex-container">
        <div>
          <div className="flex-item">Start Date: 
            <DatePicker 
              showIcon={true} 
              dateFormat="MM-dd-yyyy"
              selected={startDate} 
              onChange={(date) => setStartDate(date)} 
              minDate={Date.parse(project.date_created)}
              maxDate={endDate} />
          </div>
          <div className="flex-item">End Date:
            <DatePicker 
              showIcon={true}
              dateFormat="MM-dd-yyyy"
              selected={endDate} 
              onChange={(date) => setEndDate(date)}
              minDate={startDate}
              maxDate={new Date()} />
          </div>
          <div className="stat-label">
            Statistics to display:
            <br/>
            {/* Custom react component to display descriptions about what
                statistics will be generated when Jira/Confluence buttons
                are selected. */}
            <ConditionalTextDisplay jClick={JiraClicked} coClick={ConfluenceClicked}/>
          </div>
        </div>
      </div>

      <Link to="/reportDashboard" state={{project: project, startDate: startDate, endDate: endDate, JiraClicked: JiraClicked, ConfluenceClicked: ConfluenceClicked}}>
        <button disabled={!JiraClicked & !ConfluenceClicked} className="generate-report-button">
            Generate Report 
        </button>
      </Link>
      
      </>
    );
  };

export default ChosenProject;