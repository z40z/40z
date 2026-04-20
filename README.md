
# Detections

GraphQLTool目前尝试发现以下GraphQL引擎：

* Graphene - Python
* Ariadne - Python
* Apollo - TypeScript
* graphql-go - Go
* gqlgen - Go
* WPGraphQL - PHP
* GraphQL API for Wordpress - PHP
* Gato GraphQL - PHP
* graphql-ruby - Ruby
* graphql-php - PHP
* Hasura - Haskell
* HyperGraphQL - Java
* graphql-java - Java
* Juniper - Rust
* Sangria - Scala
* Flutter - Dart
* Diana.jl - Julia
* Strawberry - Python
* Tartiflette - Python
* Dgraph - JavaScript
* Directus - TypeScript
* AWS AppSync
* GraphQL Yoga - TypeScript
* Lighthouse - PHP
* Agoo - Ruby
* Mercurius - JavaScript
* morpheus-graphql - Haskell
* Lacinia - Clojure
* Caliban - Scala
* jaal - Golang
* absinthe-graphql - Elixir
* GraphQL.NET - Microsoft .NET
* pg_graphql - Rust
* tailcall - Rust
* Hot Chocolate - Microsoft .NET 
* Inigo - Go
* ballerina-graphql - Ballerina

# GraphQL Threat Matrix

The  GraphQLTool project uses the [GraphQL Threat Matrix Project](https://github.com/nicholasaleks/graphql-threat-matrix/) as its technology security matrix database. When  GraphQLTool successfully fingerprints a GraphQL endpoint, it will print out the threat matrix document. This document helps security engineers to identify how mature the technology is, what security features it offers, and whether it contains any CVEs.

![GraphQL Threat Matrix](/static/threat-matrix.png?raw=true "GraphQL Threat Matrix")

# Prerequisites

* python3
* requests


## Run  GraphQLTool

```
Usage: main.py -d -f -t http://example.com

Options:
  -h, --help            显示帮助信息
  -r, --noredirect      绕过3xx响应给出的重定向
  -t URL, --target=URL  带路径的目标URL
  -f, --fingerprint     指纹模式
  -d, --detect          检测模式
  -p PROXY, --proxy=PROXY
                       表单中的HTTP(S)代理URLhttp://user:pass@host:port
  -T TIMEOUT, --timeout=TIMEOUT
                       请求超时（秒）
  -o OUTPUT_FILE, --output-file=OUTPUT_FILE
                        将结果输出到文件（CSV）
  -l, --list            列出GraphQLTool能够支持的所有GraphQL技术检测
  -u USERAGENT, --user-agent=USERAGENT
                        要使用的自定义用户代理覆盖来自的用户代理头配置
  -H HEADER, --header=HEADER
                        自定义头发送(例如： "Authorization: Bearerey...").
  -w WORDLIST, --wordlist=WORDLIST
                        自定义GraphQL端点列表的路径
  -v, --version         打印当前版本并退出。
```

# Configuration

GraphQLTool并不需要大量的配置。但是，如果您需要为特定端点设置授权头或cookie之类的内容，请使用' conf.py '文件。

' ' '
# 自定义头
HEADERS = {'User-Agent':' GraphQLTool'}
 
# 自定义 cookie
COOKIES = {"PHPSESS":"DEADBEEF"}
```

使用'——user-agent'添加' user-agent'键，无论' conf.py '文件是否有，如果文件已经有，命令行参数将覆盖它。
# Example

## Fingerprinting GraphQL

下面是一个如何对一个端点进行指纹（'-f '）的示例，其中GraphQL的位置是提前已知的（' / GraphQL'）

```
python3 main.py -f -t https://demo.hypergraphql.org:8484/graphql
                 GraphQLTool - v1.0
          The fingerprinting tool for GraphQL
           Dolev Farhi <dolev@lethalbit.com>

[*] Checking if GraphQL is available at https://demo.hypergraphql.org:8484/graphql...
[*] Found GraphQL...
[*] Attempting to fingerprint...
[*] Discovered GraphQL Engine: (HyperGraphQL)
[!] Attack Surface Matrix: https://github.com/dolevf/ GraphQLTool/blob/main/docs/hypergraphql.md
[!] Technologies: Java
[!] Homepage: https://www.hypergraphql.org
[*] Completed.
```

