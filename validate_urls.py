import requests

def get_valid_urls(file_path, replacement_value):
    """
    Reads a file of URLs, replaces a placeholder, and returns a list of valid URLs.
    """
    valid_urls = []
    with open(file_path, 'r') as f:
        for url in f:
            url = url.strip()
            if url:
                # Replace the placeholder with the user-provided integer
                modified_url = url.replace("11111", str(replacement_value))
                try:
                    # Use a HEAD request to check the URL without downloading the content
                    response = requests.head(modified_url, allow_redirects=True, timeout=5)
                    # Check for a successful status code (2xx)
                    if response.status_code == 200:
                        valid_urls.append(modified_url)
                except requests.RequestException:
                    # This will catch any request-related errors (e.g., connection error, timeout)
                    pass
    return valid_urls

if __name__ == "__main__":
    file_name = "URLs.txt"
    while True:
        try:
            replacement_input = input("Please enter an integer to replace '11111' in the URLs: ")
            replacement_int = int(replacement_input)
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    validated_urls = get_valid_urls(file_name, replacement_int)
    print("\nValid URLs:")
    for url in validated_urls:
        print(url)
