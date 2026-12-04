function topoSort(n: number, edges: [number, number][]): number[] | null{
    const adj: number[][] = Array.from({length: n}, () => [])
    const indeg = new Array(n).fill(0)
    for(const [u,v] of edges){
        adj[u].push(v)
        indeg[v]++
    }
    const queue: number[] = []
    for(let i = 0; i < n; i++){
        if(indeg[i] == 0){
            queue.push(i)
        }
    }
    const order : number[] = []
    while(queue.length){
        const u = queue.shift()!
        order.push(u)
        for(const v of adj[u]){
            indeg[v]--
            if(indeg[v]==0){
                queue.push(v)
            }
        }
    }
    return order.length == n ? order : null
}