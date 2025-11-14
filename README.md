# PRA-5: Fake News Detector - Flask API Deployment

## Overview
This project implements a Fake News Detector as a REST API using Flask and deploys it on AWS Elastic Beanstalk.

## Deployment URL
**Live Application:** http://serve-sentiment-env.eba-j29ijjay.us-east-1.elasticbeanstalk.com/demo

## Author
Shabornee (ECE444 - Fall 2025)

## Performance Results

### Latency Boxplot
![Latency Performance Boxplot](latency_boxplot.png)

The boxplot visualizes the latency performance for each test case, based on 100 API calls per case.

## Generating Boxplot

Boxplot saved as: latency_boxplot.png

## SUMMARY

- **fake_news_1:**
  - Average: 79.36 ms | Min: 49.78 ms | Max: 231.62 ms
- **fake_news_2:**
  - Average: 94.98 ms | Min: 48.73 ms | Max: 1064.11 ms
- **real_news_1:**
  - Average: 86.23 ms | Min: 49.32 ms | Max: 222.34 ms
- **real_news_2:**
  - Average: 81.79 ms | Min: 50.08 ms | Max: 213.03 ms
