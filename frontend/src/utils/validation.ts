

export const emailValidation = {
  required: 'Email is required',
  pattern: {
    value: /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i,
    message: 'Please enter a valid email address'
  }
};

export const usernameValidation = {
  minLength: { value: 3, message: 'Username must be at least 3 characters' },
  maxLength: { value: 50, message: 'Username must be no more than 50 characters' },
  pattern: {
    value: /^[a-zA-Z0-9_-]+$/,
    message: 'Username can only contain letters, numbers, underscores, and hyphens'
  }
};

export const companyValidation = {
  required: 'Company is required',
  validate: (value: string) => value !== '' || 'Please select a company'
};

 