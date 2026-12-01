# Problem: WSL C++ - std::fstream does not flush to file, no matter what I do

**Date:** 2026-12-01

**Source:** Stack Overflow

**Category:** general

**Why Selected:** Trending problem in general category

## Description

I'm making a tool (in WSL connected to VSCode) and it needs to read/write JSON files, for JSON I'm using nlohmann::json , and for file i/o I'm using std::fstream . This is the code to update a file from a nlohmann::json object: // this->app_config_stream opened with: this->app_config_stream.open(<path>); std::cout << this->app_config_json.dump() << std::flush; // Works perfectly fine this->app_config_stream << this->app_config_json.dump() << std::flush; // Doesn't work this->app_config_stream.sy

## Original URL

https://stackoverflow.com/questions/80019507/wsl-c-stdfstream-does-not-flush-to-file-no-matter-what-i-do
