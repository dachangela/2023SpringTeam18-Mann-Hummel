import React from "react";
import '../css/ChosenProject.css';

/**
 * Custom react component to display descriptions about what statistics
 * will be generated when Jira and Confluence buttons are selected.
 * @param jClick Click state of the Jira button
 * @param coClick Click state of the Confluence button
 * @returns a description for the Jira and Confluence statistics
 *          depending on what options are selected.
 */
const ConditionalTextDisplay = ({ jClick, coClick }) => {
    console.log("calling text component...")
    if ( jClick && !coClick) {
        return (
            <div className="stat-text">
                <div className="stat-header">
                    Jira
                    </div>
                <ul>
                    <li>Issues completed successfully</li>
                    <li>Issues that were misunderstood</li>
                    <li>Issues that were implemented incorrectly</li>
                    <li>Issues that were moved out of the backlog</li>
                    <li>Issues that are currently in the backlog</li>
                    <li>Number of issues in the project</li>
                </ul>
            </div>
        )
    }
    else if (coClick && !jClick) {
        return (
            <div className="stat-text">
                <div className="stat-header">
                    Confluence
                    </div>
                <ul>
                    <li>Pages created</li>
                    <li>Pages updated</li>
                    <li>Pages deleted</li>
                </ul>
            </div>
        )
    }
    else if (coClick && jClick) {
        return (
            <div className="stat-text">
                <ul>
                    <div className="stat-header">
                    Jira
                    </div>
                    <li>Issues completed successfully</li>
                    <li>Issues that were misunderstood</li>
                    <li>Issues that were implemented incorrectly</li>
                    <li>Issues that were moved out of the backlog</li>
                    <li>Issues that are currently in the backlog</li>
                    <li>Number of issues in the project</li>
                    <br></br>
                    <div className="stat-header">
                    Confluence
                    </div>
                    <li>Pages created</li>
                    <li>Pages updated</li>
                    <li>Pages deleted</li>
                </ul>
            </div>
        )
    }
    else {
        return (
            <div className="stat-header">
                None
            </div>
        )
    }
  };
  
  export default ConditionalTextDisplay;