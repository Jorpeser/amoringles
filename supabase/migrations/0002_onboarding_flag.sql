-- Distinguishes "never chose a starting level" from "chose A1 on purpose",
-- so the onboarding screen (BR-1/US-02) only shows once.
alter table profiles add column onboarded boolean not null default false;
