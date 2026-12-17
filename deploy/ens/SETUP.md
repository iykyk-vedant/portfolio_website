# Optional: publish the portfolio to ENS with IPNS

This is saved for later. Nothing publishes until you copy the template into
GitHub's workflows directory, add the Filebase settings, and enable it.
This does not replace Vercel.

## Activate when ready

1. Create a dedicated IPFS bucket in Filebase and generate a bucket-scoped
   **IPFS RPC API token**. Generate a named IPNS key once using
   [Filebase's key generation endpoint](https://filebase.com/docs/ipfs/rpc-api#apiv0keygen)
   with that token. For example, use `portfolio` as the key's name. Keep the
   public key ID in the response. Do not regenerate or delete this key when updating the site.
2. In GitHub **Settings → Secrets and variables → Actions**, add
   `FILEBASE_IPFS_RPC_TOKEN` as a repository **secret**, and set
   `FILEBASE_IPNS_KEY` as a repository **variable** to the key name (for example,
   `portfolio`, not the public key ID). Never add an Ethereum wallet private key
   or recovery phrase.
3. Copy [ens-ipns.yml](ens-ipns.yml) to `.github/workflows/ens-ipns.yml` and commit
   it to `master`. Set the repository variable `ENS_PUBLISH_ENABLED` to `true`.
   Go to **Actions → Publish portfolio to ENS via IPNS → Run workflow**, using
   the `master` branch. Check the first run's summary and confirm the homepage
   and a deep link load on the IPNS gateway before changing ENS.
4. In [ENS Manager](https://app.ens.domains/vedantgharat.eth), set the Website /
   Content Hash record for `VedantGharat.eth` to the stable `ipns://…` name from
   the run summary. Confirm it matches the public key ID from step 1. This is a
   one-time wallet transaction (mainnet gas may apply). Then visit
   [vedantgharat.eth.limo](https://vedantgharat.eth.limo/). Allow time for gateway
   caches to refresh.

After activation, pushes to `master` rebuild and check the site, pin the
public `dist/` output to IPFS, and update the same IPNS name. A daily run
refreshes the record even without code changes. Updates need no new ENS
transaction. To pause publishing, set `ENS_PUBLISH_ENABLED` to `false`;
the IPNS record may expire if it is no longer refreshed. Monitor Filebase
storage usage: older builds stay pinned until you remove them. Keep the
active pin and any version you want to roll back to.

References: [Filebase IPFS RPC](https://filebase.com/docs/ipfs/rpc-api) ·
[eth.limo IPNS setup](https://eth-limo.gitbook.io/documentation/ipns-publishing/how-to-publish-to-ipns)
