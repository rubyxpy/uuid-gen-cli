#!/usr/bin/env python3
"""UUID Generator CLI - Generate and validate UUIDs from command line."""

import argparse
import sys
import uuid
import json


def generate_uuid_v1():
    """Generate a UUID version 1 (time-based)."""
    return str(uuid.uuid1())


def generate_uuid_v4():
    """Generate a UUID version 4 (random)."""
    return str(uuid.uuid4())


def generate_uuid_v5(namespace, name):
    """Generate a UUID version 5 (name-based with SHA-1)."""
    namespaces = {
        'dns': uuid.NAMESPACE_DNS,
        'url': uuid.NAMESPACE_URL,
        'oid': uuid.NAMESPACE_OID,
        'x500': uuid.NAMESPACE_X500
    }
    ns = namespaces.get(namespace.lower(), uuid.NAMESPACE_DNS)
    return str(uuid.uuid5(ns, name))


def validate_uuid(uuid_string):
    """Validate if a string is a valid UUID."""
    try:
        uuid_obj = uuid.UUID(uuid_string)
        return True, uuid_obj.version, str(uuid_obj)
    except (ValueError, AttributeError):
        return False, None, None


def format_output(uuid_string, output_format):
    """Format UUID output."""
    if output_format == 'upper':
        return uuid_string.upper()
    elif output_format == 'nohyphen':
        return uuid_string.replace('-', '')
    elif output_format == 'braces':
        return '{' + uuid_string + '}'
    elif output_format == 'json':
        return json.dumps({'uuid': uuid_string})
    return uuid_string


def main():
    parser = argparse.ArgumentParser(
        description='Generate and validate UUIDs',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Generate v1
    parser_v1 = subparsers.add_parser('v1', help='Generate UUID version 1 (time-based)')
    parser_v1.add_argument('-f', '--format', choices=['lower', 'upper', 'nohyphen', 'braces', 'json'],
                          default='lower', help='Output format')
    parser_v1.add_argument('-n', '--count', type=int, default=1, help='Number of UUIDs to generate')
    
    # Generate v4
    parser_v4 = subparsers.add_parser('v4', help='Generate UUID version 4 (random)')
    parser_v4.add_argument('-f', '--format', choices=['lower', 'upper', 'nohyphen', 'braces', 'json'],
                          default='lower', help='Output format')
    parser_v4.add_argument('-n', '--count', type=int, default=1, help='Number of UUIDs to generate')
    
    # Generate v5
    parser_v5 = subparsers.add_parser('v5', help='Generate UUID version 5 (name-based)')
    parser_v5.add_argument('name', help='Name to generate UUID from')
    parser_v5.add_argument('-ns', '--namespace', choices=['dns', 'url', 'oid', 'x500'],
                          default='dns', help='Namespace to use')
    parser_v5.add_argument('-f', '--format', choices=['lower', 'upper', 'nohyphen', 'braces', 'json'],
                          default='lower', help='Output format')
    
    # Validate
    parser_validate = subparsers.add_parser('validate', help='Validate a UUID string')
    parser_validate.add_argument('uuid', help='UUID string to validate')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == 'v1':
            for _ in range(args.count):
                uuid_str = generate_uuid_v1()
                print(format_output(uuid_str, args.format))
        
        elif args.command == 'v4':
            for _ in range(args.count):
                uuid_str = generate_uuid_v4()
                print(format_output(uuid_str, args.format))
        
        elif args.command == 'v5':
            uuid_str = generate_uuid_v5(args.namespace, args.name)
            print(format_output(uuid_str, args.format))
        
        elif args.command == 'validate':
            is_valid, version, normalized = validate_uuid(args.uuid)
            if is_valid:
                print(f"Valid UUID (version {version}): {normalized}")
                sys.exit(0)
            else:
                print("Invalid UUID", file=sys.stderr)
                sys.exit(1)
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()