import React from 'react';

/**
 * Functionality to download the raw Jira/Confluence statistics as a csv file.
 */
const CSVDownloadStatistics = ({ project_id, startDate, endDate, isJiraStats, isConfluenceStats, fileName }) => {

  const downloadCsv = () => {
    const url = "http://localhost:8080/api/statistics/download/".concat(project_id).concat("?");
    
    fetch(url + new URLSearchParams({
      start_date: startDate,
      end_date: endDate,
      jira: isJiraStats, 
      confluence: isConfluenceStats
    }), {
      method: 'GET',
      headers: {
        'Content-Type': 'application/zip', // Set the response content type to .zip
      },
    })
    .then(response => response.blob())
    .then(blob => {
      const downloadURL = URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = downloadURL;
      link.download = fileName;
      link.click();
    })
    
  };

  return (
    <button className="download-stats-button" onClick={downloadCsv}>
      Download Statistics
    </button>
  );
};

export default CSVDownloadStatistics;