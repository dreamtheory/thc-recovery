import {defineCliConfig} from 'sanity/cli'

export default defineCliConfig({
  api: {
    // THC Recovery project (organisation "ocowkrmdk"). Override with .env if needed.
    projectId: process.env.SANITY_STUDIO_PROJECT_ID || 'su8r8ion',
    dataset: process.env.SANITY_STUDIO_DATASET || 'production',
  },
  deployment: {
    // After the first `npm run deploy`, the CLI prints an appId. Paste it here
    // so later deploys go to the same hosted Studio without prompting.
    // appId: '',
    autoUpdates: true,
  },
})
