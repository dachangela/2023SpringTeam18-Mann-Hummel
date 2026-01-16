import React from 'react';
import '../css/ProjectSearch.css';
import logo from '..//images/Mann+Hummel-Logo.png';
import HomeSearchProject from "../components/HomeSearchProject";

/**
 * Starting page when app starts up. User will search for a project in
 * the Atlassian Suite and select it to generate stats in next page.
 */
const ProjectSearch = () => {
    return (
        <div className="ProjectSearch">
              <header className="ProjectSearch-header">
                <img src={logo} className="ProjectSearch-logo" alt="logo" />
                <div className="title-header">
                  SprintTrack
                </div>
                <HomeSearchProject />
              </header>
          </div>
    )
}

export default ProjectSearch;