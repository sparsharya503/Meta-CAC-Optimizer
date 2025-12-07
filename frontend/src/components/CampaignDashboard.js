import { useState } from "react";
import { Button, TextField, Card, CardContent } from "@mui/material";
import api from "../api";


export default function CampaignDashboard() {
const [budget, setBudget] = useState(500);


const create = async () => {
await api.post("/campaigns", { budget, audience: {}, creative_id: "mock123" });
alert("Campaign Created");
};


return (
<Card sx={{ p: 2 }}>
<CardContent>
<TextField
type="number"
label="Daily Budget"
margin="normal"
value={budget}
onChange={(e) => setBudget(e.target.value)}
/>
<Button variant="contained" onClick={create}>Create Campaign</Button>
</CardContent>
</Card>
);
}