import React from 'react';
import '../css/NavBar.css'; // import the CSS file for the navbar styles
import logo from '..//images/mann+hummel_sprinttrack_logo.png';
import { Link } from 'react-router-dom'
import CPSearchProject from './CPSearchProject';

/**
 * Navigation bar component. Consists of the M+H logo and CPSearchProject
 * component, where the user can search for a project to update the current
 * project. The user can also click the logo to navigate to the home page.
 */
function NavBar() {
  return (
    <>
    <div className="navbar">
        
        <div className="navbar-logo-container">
          <Link to="/" >
            <img src={logo} className="navbar-logo" alt="logo" />
          </Link>
        </div>
        
        <div className="search-project-container">
          <CPSearchProject />
        </div>
    </div>
    </>
  );
}

export default NavBar;
