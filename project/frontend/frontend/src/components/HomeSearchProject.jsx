import React, { Component } from 'react';
import Select from "react-select";
import { BsFillCaretRightFill } from "react-icons/bs";
import "../css/ProjectSearch.css";
import ConditionalLink from './ConditionalLink';
import Player from './Player';

/**
 * Component that has functionality to search for a project.
 * Used only on the ProjectSearch.js page.
 */
class HomeSearchProject extends Component {
    constructor(props) {
      super(props);
      this.state = {
        projects: [],
        project: null,
        chosen: false
      };
    }  

    componentDidMount() {
      const url = "http://localhost:8080/api/projects/";

      fetch(url) 
        .then((response) => {
          return response.json();
        })
        .then((data) => {
          this.setState({
            projects: data.Projects
          })
        })
        .catch((error) => console.log(error))
    }

    render() { 
      const options = this.state.projects;
      const project = this.state.project;
      const setProject = (params) => this.setState({project: params}) & this.setState({chosen: "true"});

      //console.log("current projects: " + this.state.projects);
      return (
        <>
        <div className="ps-project-search">
          <div className="ps-project-select-menu">
            <Select placeholder="Select a Project..." options={options} formatOptionLabel={option => `${option.project_key} - ${option.project_name}`}
                  getOptionLabel ={(option)=>option.project_key}
                  getOptionValue ={(option)=>option.project_name} 
                  value={project} 
                  onChange={setProject} />
          </div>
          <ConditionalLink to="/chosenProject" state={{project: project}} condition={this.state.chosen}>
            <button className="ps-select-button">
                <BsFillCaretRightFill />
            </button>
          </ConditionalLink>
        </div>
        
        {/* Button to play audio */}
        <div className="aud-btn">
          <Player> </Player>
        </div>

        </>
      );
    }
}
 
export default HomeSearchProject;