import React, { useState } from 'react';
import {
  Container,
  Stepper,
  Step,
  StepLabel,
  Button,
  Typography,
  Paper,
  Box,
  TextField,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Grid,
  Card,
  CardContent,
  List,
  ListItem,
  ListItemText,
  Divider,
  CircularProgress,
} from '@mui/material';
import { useNavigate } from 'react-router-dom';
import CloudUploadIcon from '@mui/icons-material/CloudUpload';

const steps = ['Project Details', 'Upload Documents', 'AI Analysis', 'Review & Launch'];

const ProjectWizard: React.FC = () => {
  const navigate = useNavigate();
  const [activeStep, setActiveStep] = useState(0);
  const [analyzing, setAnalyzing] = useState(false);

  const [projectData, setProjectData] = useState({
    name: '',
    client: '',
    methodology: 'agile',
    description: '',
  });

  const [aiGeneratedSetup, setAiGeneratedSetup] = useState<any>(null);

  const handleNext = () => {
    if (activeStep === 2) {
      // Simulate AI analysis
      setAnalyzing(true);
      setTimeout(() => {
        setAiGeneratedSetup({
          deliverables: [
            { name: 'Project Charter', phase: 'Prepare', description: 'Define project scope and objectives' },
            { name: 'Requirements Document', phase: 'Prepare', description: 'Gather and document requirements' },
            { name: 'Architecture Design', phase: 'Imagine', description: 'Design system architecture' },
            { name: 'Technical Specifications', phase: 'Imagine', description: 'Detailed technical specs' },
            { name: 'Development', phase: 'Build', description: 'Code implementation' },
            { name: 'Unit Tests', phase: 'Test', description: 'Automated testing' },
            { name: 'Deployment Plan', phase: 'Run', description: 'Production deployment strategy' },
          ],
          teamStructure: [
            { role: 'Project Manager', count: 1 },
            { role: 'Tech Lead', count: 1 },
            { role: 'Developer', count: 4 },
            { role: 'QA Engineer', count: 2 },
          ],
          governance: {
            meetingFrequency: 'Weekly',
            reportingStructure: 'PM -> Client Stakeholder',
            decisionMaking: 'Consensus-based',
          },
        });
        setAnalyzing(false);
        setActiveStep((prev) => prev + 1);
      }, 3000);
      return;
    }

    setActiveStep((prev) => prev + 1);
  };

  const handleBack = () => {
    setActiveStep((prev) => prev - 1);
  };

  const handleFinish = () => {
    // Would create project via API
    navigate('/dashboard');
  };

  const renderStepContent = (step: number) => {
    switch (step) {
      case 0:
        return (
          <Box>
            <TextField
              fullWidth
              label="Project Name"
              value={projectData.name}
              onChange={(e) => setProjectData({ ...projectData, name: e.target.value })}
              margin="normal"
              required
            />
            <TextField
              fullWidth
              label="Client Name"
              value={projectData.client}
              onChange={(e) => setProjectData({ ...projectData, client: e.target.value })}
              margin="normal"
              required
            />
            <FormControl fullWidth margin="normal">
              <InputLabel>Methodology</InputLabel>
              <Select
                value={projectData.methodology}
                label="Methodology"
                onChange={(e) => setProjectData({ ...projectData, methodology: e.target.value })}
              >
                <MenuItem value="agile">Agile</MenuItem>
                <MenuItem value="waterfall">Waterfall</MenuItem>
                <MenuItem value="hybrid">Hybrid</MenuItem>
              </Select>
            </FormControl>
            <TextField
              fullWidth
              label="Project Description"
              value={projectData.description}
              onChange={(e) => setProjectData({ ...projectData, description: e.target.value })}
              margin="normal"
              multiline
              rows={4}
            />
          </Box>
        );

      case 1:
        return (
          <Box>
            <Typography variant="h6" gutterBottom>
              Upload Project Documents
            </Typography>
            <Typography color="text.secondary" paragraph>
              Upload your Statement of Work (SOW), RFP, client vision documents, or any relevant
              specifications. The AI will analyze these to generate your project setup.
            </Typography>

            <Grid container spacing={2} mt={2}>
              <Grid item xs={12} md={6}>
                <Card variant="outlined" sx={{ p: 3, textAlign: 'center', cursor: 'pointer' }}>
                  <CloudUploadIcon sx={{ fontSize: 48, color: 'primary.main', mb: 2 }} />
                  <Typography variant="h6">Statement of Work (SOW)</Typography>
                  <Typography variant="body2" color="text.secondary">
                    Click or drag to upload
                  </Typography>
                  <Button variant="outlined" sx={{ mt: 2 }}>
                    Upload SOW
                  </Button>
                </Card>
              </Grid>
              <Grid item xs={12} md={6}>
                <Card variant="outlined" sx={{ p: 3, textAlign: 'center', cursor: 'pointer' }}>
                  <CloudUploadIcon sx={{ fontSize: 48, color: 'primary.main', mb: 2 }} />
                  <Typography variant="h6">RFP / Proposal</Typography>
                  <Typography variant="body2" color="text.secondary">
                    Click or drag to upload
                  </Typography>
                  <Button variant="outlined" sx={{ mt: 2 }}>
                    Upload RFP
                  </Button>
                </Card>
              </Grid>
              <Grid item xs={12} md={6}>
                <Card variant="outlined" sx={{ p: 3, textAlign: 'center', cursor: 'pointer' }}>
                  <CloudUploadIcon sx={{ fontSize: 48, color: 'primary.main', mb: 2 }} />
                  <Typography variant="h6">Client Vision</Typography>
                  <Typography variant="body2" color="text.secondary">
                    Click or drag to upload
                  </Typography>
                  <Button variant="outlined" sx={{ mt: 2 }}>
                    Upload Vision
                  </Button>
                </Card>
              </Grid>
              <Grid item xs={12} md={6}>
                <Card variant="outlined" sx={{ p: 3, textAlign: 'center', cursor: 'pointer' }}>
                  <CloudUploadIcon sx={{ fontSize: 48, color: 'primary.main', mb: 2 }} />
                  <Typography variant="h6">Other Documents</Typography>
                  <Typography variant="body2" color="text.secondary">
                    Click or drag to upload
                  </Typography>
                  <Button variant="outlined" sx={{ mt: 2 }}>
                    Upload Files
                  </Button>
                </Card>
              </Grid>
            </Grid>
          </Box>
        );

      case 2:
        return (
          <Box textAlign="center" py={8}>
            {analyzing ? (
              <>
                <CircularProgress size={80} />
                <Typography variant="h5" mt={4}>
                  AI is analyzing your documents...
                </Typography>
                <Typography color="text.secondary" mt={2}>
                  This may take a few moments. We're generating your project setup, deliverables,
                  team structure, and governance framework.
                </Typography>
              </>
            ) : (
              <Typography variant="h6">Click Next to start AI analysis</Typography>
            )}
          </Box>
        );

      case 3:
        return aiGeneratedSetup ? (
          <Box>
            <Typography variant="h5" gutterBottom color="success.main">
              ✓ AI Analysis Complete!
            </Typography>
            <Typography paragraph color="text.secondary">
              Review the AI-generated setup below. You can edit any section before launching your
              project.
            </Typography>

            <Grid container spacing={3} mt={2}>
              <Grid item xs={12} md={6}>
                <Card>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Deliverables ({aiGeneratedSetup.deliverables.length})
                    </Typography>
                    <List dense>
                      {aiGeneratedSetup.deliverables.map((d: any, i: number) => (
                        <ListItem key={i}>
                          <ListItemText
                            primary={d.name}
                            secondary={`${d.phase} - ${d.description}`}
                          />
                        </ListItem>
                      ))}
                    </List>
                  </CardContent>
                </Card>
              </Grid>

              <Grid item xs={12} md={6}>
                <Card>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Team Structure
                    </Typography>
                    <List dense>
                      {aiGeneratedSetup.teamStructure.map((t: any, i: number) => (
                        <ListItem key={i}>
                          <ListItemText primary={`${t.count}x ${t.role}`} />
                        </ListItem>
                      ))}
                    </List>
                  </CardContent>
                </Card>

                <Card sx={{ mt: 2 }}>
                  <CardContent>
                    <Typography variant="h6" gutterBottom>
                      Governance
                    </Typography>
                    <List dense>
                      <ListItem>
                        <ListItemText
                          primary="Meeting Frequency"
                          secondary={aiGeneratedSetup.governance.meetingFrequency}
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemText
                          primary="Reporting"
                          secondary={aiGeneratedSetup.governance.reportingStructure}
                        />
                      </ListItem>
                      <ListItem>
                        <ListItemText
                          primary="Decision Making"
                          secondary={aiGeneratedSetup.governance.decisionMaking}
                        />
                      </ListItem>
                    </List>
                  </CardContent>
                </Card>
              </Grid>
            </Grid>
          </Box>
        ) : null;

      default:
        return null;
    }
  };

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Typography variant="h4" gutterBottom>
        Create New Project
      </Typography>
      <Paper sx={{ p: 4, mt: 3 }}>
        <Stepper activeStep={activeStep} sx={{ mb: 4 }}>
          {steps.map((label) => (
            <Step key={label}>
              <StepLabel>{label}</StepLabel>
            </Step>
          ))}
        </Stepper>

        <Box sx={{ minHeight: 400 }}>{renderStepContent(activeStep)}</Box>

        <Divider sx={{ my: 3 }} />

        <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
          <Button disabled={activeStep === 0} onClick={handleBack}>
            Back
          </Button>
          <Box>
            <Button onClick={() => navigate('/dashboard')} sx={{ mr: 1 }}>
              Cancel
            </Button>
            {activeStep === steps.length - 1 ? (
              <Button variant="contained" onClick={handleFinish}>
                Launch Project
              </Button>
            ) : (
              <Button variant="contained" onClick={handleNext} disabled={analyzing}>
                {activeStep === 2 ? 'Analyze with AI' : 'Next'}
              </Button>
            )}
          </Box>
        </Box>
      </Paper>
    </Container>
  );
};

export default ProjectWizard;
