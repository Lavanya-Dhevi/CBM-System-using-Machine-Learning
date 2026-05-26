import { createTheme } from "@mui/material/styles";

const theme = createTheme({
  palette: {
    mode: "light",

    primary: {
      main: "#1976d2", // Blue – dashboards, buttons
    },
    secondary: {
      main: "#2e7d32", // Green – healthy status
    },

    error: {
      main: "#d32f2f", // Red – critical alerts
    },
    warning: {
      main: "#ed6c02", // Orange – warning alerts
    },
    success: {
      main: "#2e7d32", // Green – normal
    },

    background: {
      default: "#f4f6f8", // Dashboard background
      paper: "#ffffff",
    },
  },

  typography: {
    fontFamily: "Roboto, Arial, sans-serif",
    h5: {
      fontWeight: 600,
    },
  },
});

export default theme;
