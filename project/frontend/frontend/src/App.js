import './App.css';
import { Route, Routes } from "react-router-dom";
import ProjectSearch from './pages/ProjectSearch';
import ChosenProject from './pages/ChosenProject';
import ReportDashboard from './pages/ReportDashboard';

function App() {
  return (
    <>
      <Routes>
        <Route path="/" element={<ProjectSearch />} />
        <Route path="/chosenProject" element={< ChosenProject />} />
        <Route path="/reportDashboard" element={< ReportDashboard />} />
      </Routes>
    </>
  );
}

export default App;
