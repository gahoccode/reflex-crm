# Form Validation Example

Complete example of form validation in Reflex with computed vars and real-time feedback.

## State with Validation

```python
import reflex as rx

class FormState(rx.State):
    username: str = ""
    email: str = ""
    password: str = ""
    confirm_password: str = ""
    errors: dict = {}
    submitted: bool = False

    @rx.var
    def is_username_valid(self) -> bool:
        """Username must be at least 3 characters."""
        return len(self.username) >= 3

    @rx.var
    def is_email_valid(self) -> bool:
        """Email must contain @ symbol."""
        return "@" in self.email and "." in self.email

    @rx.var
    def is_password_valid(self) -> bool:
        """Password must be at least 8 characters."""
        return len(self.password) >= 8

    @rx.var
    def do_passwords_match(self) -> bool:
        """Passwords must match."""
        return self.password == self.confirm_password and len(self.password) > 0

    @rx.var
    def is_form_valid(self) -> bool:
        """All validations must pass."""
        return (
            self.is_username_valid and
            self.is_email_valid and
            self.is_password_valid and
            self.do_passwords_match
        )

    def submit_form(self):
        """Submit the form if valid."""
        if not self.is_form_valid:
            return rx.window_alert("Please fix the errors before submitting")

        self.submitted = True
        return rx.window_alert("Form submitted successfully!")
```

## Form Component

```python
def validation_form():
    return rx.center(
        rx.card(
            rx.vstack(
                rx.heading("Sign Up", size="7", margin_bottom="1em"),

                # Username field with validation
                rx.vstack(
                    rx.hstack(
                        rx.text("Username", weight="medium"),
                        rx.cond(
                            FormState.username != "" and ~FormState.is_username_valid,
                            rx.text("Must be at least 3 characters", color="red", size="1"),
                        ),
                        justify="between",
                        width="100%",
                    ),
                    rx.input(
                        placeholder="Enter username",
                        value=FormState.username,
                        on_change=FormState.set_username,
                    ),
                    align="start",
                    width="100%",
                ),

                # Email field with validation
                rx.vstack(
                    rx.hstack(
                        rx.text("Email", weight="medium"),
                        rx.cond(
                            FormState.email != "" and ~FormState.is_email_valid,
                            rx.text("Invalid email format", color="red", size="1"),
                        ),
                        justify="between",
                        width="100%",
                    ),
                    rx.input(
                        placeholder="Enter email",
                        type="email",
                        value=FormState.email,
                        on_change=FormState.set_email,
                    ),
                    align="start",
                    width="100%",
                ),

                # Password field with validation
                rx.vstack(
                    rx.hstack(
                        rx.text("Password", weight="medium"),
                        rx.cond(
                            FormState.password != "" and ~FormState.is_password_valid,
                            rx.text("Must be at least 8 characters", color="red", size="1"),
                        ),
                        justify="between",
                        width="100%",
                    ),
                    rx.input(
                        placeholder="Enter password",
                        type="password",
                        value=FormState.password,
                        on_change=FormState.set_password,
                    ),
                    align="start",
                    width="100%",
                ),

                # Confirm password field
                rx.vstack(
                    rx.hstack(
                        rx.text("Confirm Password", weight="medium"),
                        rx.cond(
                            FormState.confirm_password != "" and ~FormState.do_passwords_match,
                            rx.text("Passwords do not match", color="red", size="1"),
                        ),
                        justify="between",
                        width="100%",
                    ),
                    rx.input(
                        placeholder="Confirm password",
                        type="password",
                        value=FormState.confirm_password,
                        on_change=FormState.set_confirm_password,
                    ),
                    align="start",
                    width="100%",
                ),

                # Submit button (disabled when invalid)
                rx.button(
                    "Sign Up",
                    disabled=~FormState.is_form_valid,
                    on_click=FormState.submit_form,
                    width="100%",
                    size="3",
                ),

                spacing="3",
                width="100%",
            ),
            max_width="400px",
            padding="2em",
        ),
        min_height="100vh",
    )
```

## Success Message

```python
@rx.page(route="/signup")
def signup_page():
    return rx.vstack(
        rx.cond(
            FormState.submitted,
            rx.center(
                rx.callout(
                    rx.vstack(
                        rx.heading("Welcome!", size="5"),
                        rx.text(f"Your account has been created, {FormState.username}!"),
                        rx.button("Go to Dashboard", on_click=rx.redirect("/dashboard")),
                        spacing="2",
                    ),
                    icon="check",
                    color_scheme="green",
                    variant="soft",
                    size="3",
                ),
            ),
            validation_form(),
        ),
    )
```

## Key Features

1. **Real-time validation**: Uses computed vars for instant feedback
2. **Visual feedback**: Shows error messages inline
3. **Disabled submit**: Button disabled until form is valid
4. **Password matching**: Validates passwords match
5. **Success state**: Shows success message after submission
6. **Responsive layout**: Works on mobile and desktop

## Extension Ideas

- Add password strength indicator
- Check if username already exists
- Add terms and conditions checkbox
- Implement email verification
- Add CAPTCHA integration
