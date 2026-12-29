#include <iostream>
#include <vector>
#include <queue>
#include <functional>
using namespace std;
struct Edge { int to, length, stairs; };
int main(){
    int n,m,k;
    cin>>n>>m>>k;
    vector<vector<Edge>> graph(n);
    while(m--){
        int u,v,w,s;
        cin>>u>>v>>w>>s;
        graph[u].push_back({v,w,s});
        graph[v].push_back({u,w,s});
    }
    vector<int> starts(k);
    for(int &s:starts) cin>>s;
    // One shortest-path tree per origin and walking preference.
    for(int avoid=0;avoid<=1;avoid++) for(int s:starts){
        using Item=pair<int,int>;
        priority_queue<Item,vector<Item>,greater<Item>> heap;
        vector<int> dist(n,1000000000),prev(n,-1);
        dist[s]=0;
        heap.push({0,s});
        while(!heap.empty()){
            auto [d,u]=heap.top(); heap.pop();
            if(d!=dist[u]) continue;
            for(auto [v,w,stairs]:graph[u]){
                if(avoid && stairs) continue;
                if(d+w>=dist[v]) continue;
                dist[v]=d+w;
                prev[v]=u;
                heap.push({dist[v],v});
            }
        }
        for(int v:prev) cout<<v<<' ';
        cout<<'\n';
    }
}
