# Decisions

## 1. Store both "only" and "yes" places, show "only" by default

**Decision:** We store fully gluten-free places (`only`) and places that offer
some gluten-free food (`yes`). By default, users see only the first group.
They can turn on the second group with a filter, and it is always clearly labeled.

**Alternatives:**
- Store only `only` places: safer, but users get far fewer options.
- Show everything by default: more results, but risky for people with celiac disease.

**Why:** OpenStreetMap does not tell us if a `yes` place prepares gluten-free food
separately. A wrong assumption can harm someone with celiac disease, so the
default is strict.