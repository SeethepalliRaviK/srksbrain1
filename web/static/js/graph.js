// Fetch and display the knowledge graph
fetch('/api/graph')
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            document.getElementById('document-content').innerHTML = `<p>Error: ${data.error}</p>`;
            return;
        }

        // Create vis.js network
        const container = document.getElementById('network');
        const graphData = {
            nodes: new vis.DataSet(data.nodes),
            edges: new vis.DataSet(data.edges)
        };

        const options = {
            physics: {
                enabled: true,
                stabilization: {
                    iterations: 200
                }
            },
            interaction: {
                hover: true
            },
            nodes: {
                shape: 'box',
                margin: 10,
                widthConstraint: {
                    maximum: 200
                }
            },
            edges: {
                smooth: {
                    type: 'continuous'
                }
            }
        };

        const network = new vis.Network(container, graphData, options);

        // Click handler to show document details
        network.on('click', function(params) {
            if (params.nodes.length > 0) {
                const nodeId = params.nodes[0];
                fetch(`/api/document/${nodeId}`)
                    .then(response => response.json())
                    .then(doc => {
                        if (doc.error) {
                            document.getElementById('document-content').innerHTML = `<p>Error: ${doc.error}</p>`;
                        } else {
                            document.getElementById('document-content').innerHTML = `
                                <h3>${doc.filename}</h3>
                                <p>${doc.content}</p>
                            `;
                        }
                    });
            }
        });
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById('document-content').innerHTML = `<p>Failed to load graph: ${error}</p>`;
    });
