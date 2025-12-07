import { useState } from "react";
import { TextField, Button, Card, CardContent } from "@mui/material";
import api from "../api";


export default function CreativeUploader() {
const [form, setForm] = useState({ name: "", description: "", image_url: "" });


const submit = async () => {
await api.post("/creatives", form);
alert("Creative uploaded");
};


return (
<Card sx={{ p: 2 }}>
<CardContent>
<TextField fullWidth label="Name" margin="normal" onChange={e => setForm({ ...form, name: e.target.value })} />
<TextField fullWidth label="Description" margin="normal" onChange={e => setForm({ ...form, description: e.target.value })} />
<TextField fullWidth label="Image URL" margin="normal" onChange={e => setForm({ ...form, image_url: e.target.value })} />
<Button variant="contained" onClick={submit}>Upload</Button>
</CardContent>
</Card>
);
}