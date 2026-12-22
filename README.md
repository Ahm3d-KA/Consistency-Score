# Consistency Score for Anki

Adds a consistency score for Anki which tells shows you consistent you have been over the past few months. I really like having a streak but having a super long streak is stressful and I know if it resets to 0 I might lose some motivation. So I've created this plugin which makes it a bit easier for you when you lose your streak

## How the score works
Every day gets a credit between 0 and 1. 1 means you hit your target number of reviews. 0 means you did no reviews that day. These credits impact your consistency score. Recent days have a larger impact on your score. 

┌────────────┬──────┬────────────────────────────────────┐
│   Preset   │  k (remove k)  │               Reacts               │
├────────────┼──────┼────────────────────────────────────┤
│ Gentle     │ 0.05 │ slowest: small dips, slow recovery │
├────────────┼──────┼────────────────────────────────────┤
│ Balanced   │ 0.10 │ medium (Medito's value)            │
├────────────┼──────┼────────────────────────────────────┤
│ Responsive │ 0.20 │ fastest: big dips, fast recovery   │

## Installation
Install this plugin via AnkiWeb

## Video
Find the video explaining this plugin here

## Settings

## Credits and license 
Inspired by Medito consistency score. 
