#!/bin/bash
set -e

echo "Waiting for MySQL to be ready..."
until mysqladmin ping -h localhost -u root --password=root_secret_password --silent; do
    sleep 2
done

echo "Downloading HR schema SQL file..."
curl -o /hr-schema-mysql.sql https://raw.githubusercontent.com/nomemory/hr-schema-mysql/master/hr-schema-mysql.sql

echo "Importing HR schema into database..."
mysql -h localhost -u root --password=root_secret_password db_DEV_hr < /hr-schema-mysql.sql

echo "HR schema imported successfully!"