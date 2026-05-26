import { useEffect, useState } from "react";
import { checkHealth } from "../api/healthApi";

const TestConnection = () => {
  const [status, setStatus] = useState("");

  useEffect(() => {
    checkHealth()
      .then((data) => setStatus(data.status))
      .catch(() => setStatus("Backend not reachable"));
  }, []);

  return <h2>{status}</h2>;
};

export default TestConnection;
