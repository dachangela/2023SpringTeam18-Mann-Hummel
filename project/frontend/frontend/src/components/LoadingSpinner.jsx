import React from "react";
import "../css/LoadingSpinner.css";

/**
 * Loads in a gif while a page is being rendered 
 * @returns a loading animation of a running-man
 */
export default function LoadingSpinner() {
  return (
    <div className="loading">
      <div className="running-man"></div>
    </div>
  );
}