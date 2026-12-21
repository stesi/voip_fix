# VoIP Fix WSS

[![License: OPL-1](https://img.shields.io/badge/license-OPL--1-F1972B.svg)](https://www.odoo.com/documentation/20.0/legal/licenses.html) [![Odoo 20.0](https://img.shields.io/badge/Odoo-20.0-F1972B.svg)](https://www.odoo.com)

Makes the Odoo VoIP softphone reachable on PBXs served over a secure WebSocket (wss://).

## Features

- When the VoIP WebSocket URL starts with wss://, the SIP contact header advertises the wss transport instead of ws, so incoming calls reach the browser softphone.

## Configuration

- Set the PBX WebSocket URL (wss://...) in Settings > Discuss > VoIP.

## Changelog

### 20.0.1.0.0

- Migration to Odoo 20.0: patch moved to @voip/core/web/user_agent, WebSocket URL read from voip.config.

## Credits

**Authors**

* STeSI Consulting

**Contributors**

* Michele Di Croce
* Francesco Moccia
