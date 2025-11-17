import React from 'react';
import {
  Container,
  Grid,
  Paper,
  Typography,
  Button,
  Card,
  CardContent,
  CardActions,
  Box,
  Chip,
} from '@mui/material';
import { useNavigate } from 'react-router-dom';
import AddIcon from '@mui/icons-material/Add';
import FolderIcon from '@mui/icons-material/Folder';

const Dashboard: React.FC = () => {
  const navigate = useNavigate();

  // Mock data - would come from API
  const projects = [
    {
      id: '1',
      name: 'ERP Implementation',
      client: 'Acme Corp',
      phase: 'Build',
      status: 'Active',
      healthScore: 'green',
      completionPercentage: '65%',
    },
    {
      id: '2',
      name: 'Digital Transformation',
      client: 'TechCo Inc',
      phase: 'Imagine',
      status: 'Active',
      healthScore: 'yellow',
      completionPercentage: '32%',
    },
  ];

  const getHealthColor = (score: string) => {
    switch (score) {
      case 'green':
        return 'success';
      case 'yellow':
        return 'warning';
      case 'red':
        return 'error';
      default:
        return 'default';
    }
  };

  return (
    <Container maxWidth="xl" sx={{ mt: 4, mb: 4 }}>
      {/* Header */}
      <Box display="flex" justifyContent="space-between" alignItems="center" mb={4}>
        <Typography variant="h3" component="h1">
          AI Project Delivery Platform
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={() => navigate('/projects/new')}
          size="large"
        >
          New Project
        </Button>
      </Box>

      {/* Stats Overview */}
      <Grid container spacing={3} mb={4}>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h4">{projects.length}</Typography>
            <Typography color="text.secondary">Active Projects</Typography>
          </Paper>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h4">12</Typography>
            <Typography color="text.secondary">Team Members</Typography>
          </Paper>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h4">45</Typography>
            <Typography color="text.secondary">Deliverables</Typography>
          </Paper>
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h4">8</Typography>
            <Typography color="text.secondary">RAID Items</Typography>
          </Paper>
        </Grid>
      </Grid>

      {/* Projects Grid */}
      <Typography variant="h5" gutterBottom>
        Your Projects
      </Typography>
      <Grid container spacing={3}>
        {projects.map((project) => (
          <Grid item xs={12} sm={6} md={4} key={project.id}>
            <Card>
              <CardContent>
                <Box display="flex" alignItems="center" mb={2}>
                  <FolderIcon sx={{ mr: 1, fontSize: 40, color: 'primary.main' }} />
                  <Box>
                    <Typography variant="h6">{project.name}</Typography>
                    <Typography variant="body2" color="text.secondary">
                      {project.client}
                    </Typography>
                  </Box>
                </Box>

                <Box mb={2}>
                  <Chip
                    label={project.phase}
                    size="small"
                    color="primary"
                    sx={{ mr: 1 }}
                  />
                  <Chip
                    label={project.status}
                    size="small"
                    color={getHealthColor(project.healthScore)}
                  />
                </Box>

                <Typography variant="body2" color="text.secondary" mb={1}>
                  Completion: {project.completionPercentage}
                </Typography>
                <Box
                  sx={{
                    width: '100%',
                    height: 8,
                    bgcolor: 'grey.200',
                    borderRadius: 1,
                  }}
                >
                  <Box
                    sx={{
                      width: project.completionPercentage,
                      height: '100%',
                      bgcolor: 'primary.main',
                      borderRadius: 1,
                    }}
                  />
                </Box>
              </CardContent>
              <CardActions>
                <Button
                  size="small"
                  onClick={() => navigate(`/projects/${project.id}`)}
                >
                  View Details
                </Button>
                <Button
                  size="small"
                  onClick={() => navigate(`/projects/${project.id}/deliverables`)}
                >
                  Deliverables
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* AI Assistant (ChatBot placeholder) */}
      <Paper
        sx={{
          position: 'fixed',
          bottom: 20,
          right: 20,
          width: 60,
          height: 60,
          borderRadius: '50%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          bgcolor: 'primary.main',
          color: 'white',
          cursor: 'pointer',
          '&:hover': {
            bgcolor: 'primary.dark',
          },
        }}
      >
        <Typography variant="h5">💬</Typography>
      </Paper>
    </Container>
  );
};

export default Dashboard;
