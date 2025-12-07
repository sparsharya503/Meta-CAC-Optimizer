import CreativeUploader from "./components/CreativeUploader";
import CampaignDashboard from "./components/CampaignDashboard";
import { Container } from "@mui/material";


export default function App() {
return (
<Container sx={{ mt: 4 }}>
<h2>Meta CAC Optimizer</h2>
<CreativeUploader />
<CampaignDashboard />
</Container>
);
}