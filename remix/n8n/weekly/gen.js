const fs = require('fs');
const J = f => JSON.stringify(fs.readFileSync(f, 'utf8'));
const code = `import { workflow, node, trigger, expr } from '@n8n/workflow-sdk';

const weekly = trigger({ type: 'n8n-nodes-base.scheduleTrigger', version: 1.2, config: { name: 'Saturday 9am', parameters: { rule: { interval: [ { field: 'cronExpression', expression: '0 9 * * 6' } ] } } } });
const manual = trigger({ type: 'n8n-nodes-base.manualTrigger', version: 1, config: { name: 'Run By Hand' } });

const settings = node({ type: 'n8n-nodes-base.set', version: 3.4, config: { name: 'Settings', executeOnce: true, parameters: { mode: 'manual', includeOtherFields: false, assignments: { assignments: [
  { id: 'w1', name: 'week_end', value: expr("{{ $now.setZone('America/New_York').toFormat('yyyy-MM-dd') }}"), type: 'string' },
  { id: 'w2', name: 'draft_model', value: 'openai/gpt-6.2-sol', type: 'string' },
  { id: 'w3', name: 'backup_model', value: 'google/gemini-3.8-flash', type: 'string' }
] } } } });

const sb = { authentication: 'predefinedCredentialType', nodeCredentialType: 'supabaseApi' };
const sbCred = { supabaseApi: { id: 'EopK9rDuglrCdkiF', name: 'Supabase Peptide Miracles Production' } };
const orCred = { httpBearerAuth: { id: 'SVSDm02sBIRA2I5k', name: 'OpenRouter API Key' } };
const orAuth = { authentication: 'genericCredentialType', genericAuthType: 'httpBearerAuth' };

const pick = node({ type: 'n8n-nodes-base.httpRequest', version: 4.2, config: { name: 'Pick Sources', executeOnce: true, retryOnFail: true, maxTries: 3, waitBetweenTries: 5000, credentials: sbCred,
  parameters: { ...sb, method: 'POST', url: 'https://qlcmgxgwpzmiebzxflai.supabase.co/rest/v1/rpc/remix_sources',
    sendBody: true, specifyBody: 'json', jsonBody: expr("{{ JSON.stringify({ p_week_end: $('Settings').first().json.week_end }) }}"), options: {} } } });

const build = node({ type: 'n8n-nodes-base.code', version: 2, config: { name: 'Build Draft Request', parameters: { mode: 'runOnceForAllItems', language: 'javaScript', jsCode: ${J('build_request.js')} } } });

const draft = node({ type: 'n8n-nodes-base.httpRequest', version: 4.2, config: { name: 'Draft Copy', onError: 'continueRegularOutput', retryOnFail: true, maxTries: 2, waitBetweenTries: 3000, credentials: orCred,
  parameters: { ...orAuth, method: 'POST', url: 'https://openrouter.ai/api/v1/chat/completions',
    sendBody: true, specifyBody: 'json', jsonBody: expr("{{ JSON.stringify($json.body) }}"), options: { timeout: 120000 } } } });

const parse = node({ type: 'n8n-nodes-base.code', version: 2, config: { name: 'Parse Draft', parameters: { mode: 'runOnceForEachItem', language: 'javaScript', jsCode: ${J('parse_draft.js')} } } });

const items = node({ type: 'n8n-nodes-base.code', version: 2, config: { name: 'HIP Items', parameters: { mode: 'runOnceForAllItems', language: 'javaScript', jsCode: ${J('hip_items.js')} } } });

const hip = node({ type: 'n8n-nodes-base.executeWorkflow', version: 1.2, config: { name: 'HIP Humanizer', onError: 'continueRegularOutput', parameters: { workflowId: { __rl: true, value: 'pyuhELyCRbWg36cv', mode: 'id' }, workflowInputs: { mappingMode: 'defineBelow', value: {} }, mode: 'once', options: { waitForSubWorkflow: true } } } });

const rows = node({ type: 'n8n-nodes-base.code', version: 2, config: { name: 'Build Queue Rows', parameters: { mode: 'runOnceForAllItems', language: 'javaScript', jsCode: ${J('build_rows.js')} } } });

const save = node({ type: 'n8n-nodes-base.httpRequest', version: 4.2, config: { name: 'Save To Review Queue', retryOnFail: true, maxTries: 3, waitBetweenTries: 5000, credentials: sbCred,
  parameters: { ...sb, method: 'POST', url: 'https://qlcmgxgwpzmiebzxflai.supabase.co/rest/v1/remix_queue?on_conflict=week_end,source_carousel_id',
    sendHeaders: true, headerParameters: { parameters: [ { name: 'Prefer', value: 'resolution=ignore-duplicates,return=minimal' } ] },
    sendBody: true, specifyBody: 'json', jsonBody: expr("{{ JSON.stringify($json.rows) }}"), options: {} } } });

export default workflow('weekly-remix', '[Content] Weekly Remix Drafts (review only)')
  .add(weekly).to(settings)
  .add(manual).to(settings)
  .add(settings).to(pick).to(build).to(draft).to(parse).to(items).to(hip).to(rows).to(save);
`;
fs.writeFileSync('weekly_wf.js', code);
console.log(code.length);
