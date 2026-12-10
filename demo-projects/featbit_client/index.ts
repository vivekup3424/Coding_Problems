import { FbClientBuilder, UserBuilder } from '@featbit/node-server-sdk';

const flagKey = 'platform-agent-raspbian';

// this is the environment's *server* secret; set FEATBIT_SDK_KEY in .env to override it
const sdkKey = process.env.FEATBIT_SDK_KEY ?? 'nftn74MWPkqu56M1cxyMagiHtY62s8akWbarh4TQn7Fg';

// initialization
const fbClient = new FbClientBuilder()
  .sdkKey(sdkKey)
  .streamingUri('wss://featbit-evaluation-server.keus.in')
  .eventsUri('https://featbit-evaluation-server.keus.in')
  .build();

// the server SDK evaluates per user, so the user is passed to each call
const user = new UserBuilder('platform_agent_Keus-5d176c23-749f-4df5-86bc-1d5a85e242db_manager')
  .name('Platform Agent - Keus-5d176c23-749f-4df5-86bc-1d5a85e242db')
  .build();

const defaultValue: unknown = {}; // returned when the flag can't be evaluated

try {
  await fbClient.waitForInitialization();
} catch (err) {
  console.error('FeatBit failed to initialize:', err);
}

// evaluation (the flag is a JSON flag on FeatBit)
let flagValue: unknown = await fbClient.jsonVariation(flagKey, user, defaultValue);
console.log(`flag '${flagKey}' =`, JSON.stringify(flagValue,null,2));

// subscribe to flag change
// the event only says the flag's config changed, so re-evaluate to get the new value
fbClient.on(`update:${flagKey}`, async () => {
  const oldValue = flagValue;
  flagValue = await fbClient.jsonVariation(flagKey, user, defaultValue);
  console.log(`flag '${flagKey}' changed:`, oldValue, '->', flagValue);
});

// flush pending events before exit
process.on('SIGINT', async () => {
  await fbClient.close();
  process.exit(0);
});
