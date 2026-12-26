# Problem: Symfony 1.4 dev logging not working

**Date:** 2026-12-27

**Source:** Stack Overflow

**Category:** general

**Why Selected:** Trending problem in general category

## Description

I'm having trouble getting dev environment logs to work in Symfony 1.4.8. Meanwhile, logs in prod environment works perfectly with the same settings. I'm not sure what is wrong with my dev environment. The ideas is to log messages in Action and Template files using the following code: sfContext::getInstance()->getLogger()->err('Error Message Here!!!'); However, error message did not appear in frontend_dev.log in dev environment. To enable logging, I modified settings.yml and factories.yml; I cle

## Original URL

https://stackoverflow.com/questions/8160352/symfony-1-4-dev-logging-not-working
