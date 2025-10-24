#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <arpa/inet.h>

// Define the port the server will listen on
#define PORT 8080
// Define a buffer size for reading client requests
#define BUFFER_SIZE 1024

// Function to handle errors and exit
void handle_error(const char *message) {
    perror(message);
    exit(EXIT_FAILURE);
}

int main() {
    int server_fd, client_socket;
    struct sockaddr_in address;
    int addrlen = sizeof(address);
    char buffer[BUFFER_SIZE] = {0};

    // --- 1. Create the Server Socket ---
    // AF_INET: Address family for IPv4
    // SOCK_STREAM: Socket type for TCP (connection-oriented)
    // 0: Default protocol (TCP for SOCK_STREAM)
    if ((server_fd = socket(AF_INET, SOCK_STREAM, 0)) == 0) {
        handle_error("socket failed");
    }

    // --- (Optional) Set socket options to allow reusing the address/port ---
    // This is useful to avoid "Address already in use" errors on restart
    int opt = 1;
    if (setsockopt(server_fd, SOL_SOCKET, SO_REUSEADDR | SO_REUSEPORT, &opt, sizeof(opt))) {
        handle_error("setsockopt");
    }

    // --- 2. Bind the Socket to an Address and Port ---
    address.sin_family = AF_INET;
    address.sin_addr.s_addr = INADDR_ANY; // Listen on all available network interfaces
    address.sin_port = htons(PORT); // Convert port number to network byte order

    if (bind(server_fd, (struct sockaddr *)&address, sizeof(address)) < 0) {
        handle_error("bind failed");
    }

    // --- 3. Listen for Incoming Connections ---
    // The second argument is the backlog, the maximum length of the pending connections queue
    if (listen(server_fd, 3) < 0) {
        handle_error("listen failed");
    }

    printf("Server listening on http://localhost:%d\n", PORT);

    // --- 4. Main Server Loop to Accept and Handle Connections ---
    while (1) {
        printf("\n++++ Waiting for a new connection ++++\n\n");

        // Accept an incoming connection. This is a blocking call.
        if ((client_socket = accept(server_fd, (struct sockaddr *)&address, (socklen_t*)&addrlen)) < 0) {
            handle_error("accept failed");
        }
        
        // Print the client's IP address
        char client_ip[INET_ADDRSTRLEN];
        inet_ntop(AF_INET, &address.sin_addr, client_ip, INET_ADDRSTRLEN);
        printf("Connection accepted from %s:%d\n", client_ip, ntohs(address.sin_port));

        // Read the client's HTTP request into the buffer
        read(client_socket, buffer, BUFFER_SIZE);
        printf("--- Client Request ---\n%s\n----------------------\n", buffer);

        // --- 5. Send the HTTP Response ---
        // A minimal valid HTTP/1.1 response
        const char *http_response = 
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/html; charset=UTF-8\r\n"
            "Content-Length: 155\r\n"
            "\r\n"
            "<!DOCTYPE html>\r\n"
            "<html>\r\n"
            "<head><title>C Web Server</title></head>\r\n"
            "<body><h1>Hello, World!</h1><p>This response came from a simple C server.</p></body>\r\n"
            "</html>";

        write(client_socket, http_response, strlen(http_response));
        printf("--- HTTP Response Sent ---\n");

        // --- 6. Close the Client Socket ---
        close(client_socket);
    }

    // The server will loop forever, but a close call would go here in a real app
    // close(server_fd); 

    return 0;
}
