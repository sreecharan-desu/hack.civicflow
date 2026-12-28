# Security remediation: MongoDB Atlas URI in git history

## What happened

A MongoDB Atlas connection string, including a database username and password, was committed in `.env.example`. Later commits removed it from the file, but it remains readable in the public git history. GitHub secret scanning reports it as alert #1, marked as publicly leaked.

The current code does not use MongoDB. That does not make the credential safe: it may still grant access to the database until it is revoked. History is deliberately not rewritten, because a rewrite cannot recall copies that were already cloned, forked, or cached. Revoking the credential is what closes the exposure.

## Rotation steps

These need access to the MongoDB Atlas project and to this repository's settings.

- [ ] In Atlas, open **Database Access** and delete the exposed database user. If something still needs it, change its password to a long random one instead.
- [ ] Check for other users that share the same password, and rotate those too.
- [ ] Review the Atlas **access logs** (database access history) and the project activity feed for connections or changes you do not recognise, from the first commit of this repository (January 2026) onwards.
- [ ] Review the Atlas **IP access list**. Remove `0.0.0.0/0` and any address that is no longer needed.
- [ ] Update every deployment that used the old credential. Remove stale `MONGODB_URI` values from Vercel environment variables, GitHub Actions secrets, and any other host.
- [ ] Once the credential no longer works, close the alert under **Security → Secret scanning** as **Revoked**.

If the logs show unknown access, treat the data in that cluster as exposed and check it for unexpected changes.

## Preventing a repeat

- Keep real values only in `.env` (git-ignored), GitHub Actions secrets, or Vercel environment variables.
- Leave secret fields in `.env.example` blank. `tests/test_repo_hygiene.py` enforces this.
- Enable GitHub **secret scanning push protection** for the repository.
