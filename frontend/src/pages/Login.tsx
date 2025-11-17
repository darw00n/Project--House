import React from 'react';
import { Container, Paper, TextField, Button, Typography, Box } from '@mui/material';

const Login: React.FC = () => {
  return (
    <Container maxWidth="sm" sx={{ mt: 8 }}>
      <Paper sx={{ p: 4 }}>
        <Typography variant="h4" gutterBottom>Login</Typography>
        <TextField fullWidth label="Email" type="email" margin="normal" />
        <TextField fullWidth label="Password" type="password" margin="normal" />
        <Button fullWidth variant="contained" sx={{ mt: 2 }}>Login</Button>
      </Paper>
    </Container>
  );
};

export default Login;
