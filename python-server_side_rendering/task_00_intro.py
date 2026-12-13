#!/usr/bin/python3
"""Simple templating program that creates invitation files."""
import logging


def generate_invitations(template, attendees):
    """Create one output file for each attendee using the template."""
    # check the types of the inputs
    if not isinstance(template, str):
        logging.error("Invalid input type: template should be a string, "
                      "got {}".format(type(template).__name__))
        return
    if not isinstance(attendees, list):
        logging.error("Invalid input type: attendees should be a list, "
                      "got {}".format(type(attendees).__name__))
        return
    for attendee in attendees:
        if not isinstance(attendee, dict):
            logging.error("Invalid input type: attendees should be a list "
                          "of dictionaries, found {} in the "
                          "list".format(type(attendee).__name__))
            return

    # check for empty inputs
    if template == "":
        logging.error("Template is empty, no output files generated.")
        return
    if len(attendees) == 0:
        logging.error("No data provided, no output files generated.")
        return

    keys = ["name", "event_title", "event_date", "event_location"]

    for number, attendee in enumerate(attendees, 1):
        text = template
        for key in keys:
            value = attendee.get(key)
            if value is None:
                value = "N/A"
            text = text.replace("{" + key + "}", str(value))

        filename = "output_{}.txt".format(number)
        try:
            with open(filename, "w") as f:
                f.write(text)
        except OSError as error:
            logging.error("Could not write {}: {}".format(filename, error))
