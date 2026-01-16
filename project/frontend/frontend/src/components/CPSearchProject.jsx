import React, { Component } from 'react';
import Select from "react-select";
import "../css/ChosenProject.css";
import { useNavigate } from 'react-router-dom';

/**
 * Component with functionality to search for a project.
 * Used on NavBar component.
 */
class CPSearchProject extends Component {

    constructor(props) {
      super(props);
      this.state = {
        projects: [],
        project: null,
        chosen: false
      };

      this.handleSelectChange = this.handleSelectChange.bind(this);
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
    /**
     * Handles the change when a new project is selected and updates 
     * the existing project to the new project.
     * @param {*} project new project that is selected
     */
    handleSelectChange = (project) => {
      this.setState({ project });
      const { navigate } = this.props;
      navigate('/chosenProject', { state: { project: project }});
    }

    render() { 
      const options = this.state.projects;
      //console.log(this.state.projects);
      const project = this.state.project;

      return (
        <>
            <Select placeholder="Select a Project..." options={options} formatOptionLabel={option => `${option.project_key} - ${option.project_name}`}
                getOptionLabel ={(option)=>option.project_key}
                getOptionValue ={(option)=>option.project_name} 
                value={project} 
                onChange={this.handleSelectChange} />
        </>
      );
    }
}
 
export default function Search(props) {
  const navigate = useNavigate();
  return <CPSearchProject {...props} navigate={navigate} />;
}