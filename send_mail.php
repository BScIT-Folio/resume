if ($_SERVER['REQUEST_METHOD'] === 'POST') {
// Replace with your email
$to = 'sir.karabom@gmail.com';
$subject = htmlspecialchars($_POST['subject']);
$message = htmlspecialchars($_POST['message']);
$name = htmlspecialchars($_POST['name']);
$email = htmlspecialchars($_POST['email']);

// Email headers
$headers = "From: $name <$email>\r\n";
    $headers .= "Reply-To: $email\r\n";
    $headers .= "Content-Type: text/plain; charset=UTF-8\r\n";

    // Validate inputs
    if (filter_var($email, FILTER_VALIDATE_EMAIL) && !empty($name) && !empty($message)) {
    // Send the email
    if (mail($to, $subject, $message, $headers)) {
    echo json_encode(['status' => 'success', 'message' => 'Email sent successfully!']);
    } else {
    echo json_encode(['status' => 'error', 'message' => 'Failed to send email.']);
    }
    } else {
    echo json_encode(['status' => 'error', 'message' => 'Invalid input.']);
    }
    } else {
    http_response_code(405); // Method Not Allowed
    echo json_encode(['status' => 'error', 'message' => 'Invalid request method.']);
    }