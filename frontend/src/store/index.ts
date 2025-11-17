import { configureStore } from '@reduxjs/toolkit';

// Define initial state and reducers
const initialState = {
  auth: {
    user: null,
    token: null,
    isAuthenticated: false,
  },
  projects: {
    currentProject: null,
    projects: [],
  },
};

const rootReducer = (state = initialState, action: any) => {
  switch (action.type) {
    case 'auth/login':
      return {
        ...state,
        auth: {
          user: action.payload.user,
          token: action.payload.token,
          isAuthenticated: true,
        },
      };
    case 'auth/logout':
      return {
        ...state,
        auth: {
          user: null,
          token: null,
          isAuthenticated: false,
        },
      };
    default:
      return state;
  }
};

export const store = configureStore({
  reducer: rootReducer,
});

export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;
