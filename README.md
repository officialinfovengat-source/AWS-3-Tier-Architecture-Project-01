# AWS 3-Tier Architecture - Project 01

## Student Details
- Name: Vengatesh G
- Course: AI-Powered Cloud Computing & DevOps
- Institute: HCL GUVI

## Project Overview
Building scalable, secure and high-performance web applications using AWS 3-Tier Architecture.

## AWS Services
- Amazon VPC
- Amazon EC2
- Application Load Balancer
- Auto Scaling Group
- Amazon RDS MySQL
- NAT Gateway
- Internet Gateway
- IAM
- CloudWatch

## Architecture
User -> Public ALB -> Nginx Web Server -> Internal ALB -> Flask Application -> RDS MySQL

## Technologies
Python, Flask, MySQL, Nginx, HTML and Linux.

## Repository Files
- app.py - Flask application
- nginx.conf - Sample web server configuration
- database.sql - Database setup
- requirements.txt - Python dependencies
- Project PDF - Documentation and screenshots

## Security
Database credentials must be configured through environment variables and must not be committed to GitHub.

## Project Objective
Implement a scalable and secure three-tier web application on AWS.
