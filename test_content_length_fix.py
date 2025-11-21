#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Test for Content-Length header fix."""

import sys
sys.path.insert(0, '.')

from requests.models import Request, PreparedRequest

def test_get_request_no_content_length():
    """Test that GET request without body does not have Content-Length header."""
    req = Request('GET', 'http://example.com')
    prepared = req.prepare()
    
    print("Test 1: GET request without body")
    print("Headers:", dict(prepared.headers))
    print("Has Content-Length:", 'Content-Length' in prepared.headers)
    
    if 'Content-Length' in prepared.headers:
        print("FAIL: GET request should not have Content-Length header")
        return False
    else:
        print("PASS: GET request does not have Content-Length header")
        return True

def test_post_request_with_body():
    """Test that POST request with body has Content-Length header."""
    req = Request('POST', 'http://example.com', data='test data')
    prepared = req.prepare()
    
    print("\nTest 2: POST request with body")
    print("Headers:", dict(prepared.headers))
    print("Has Content-Length:", 'Content-Length' in prepared.headers)
    
    if 'Content-Length' in prepared.headers:
        print("PASS: POST request has Content-Length header")
        print("Content-Length value:", prepared.headers['Content-Length'])
        return True
    else:
        print("FAIL: POST request should have Content-Length header")
        return False

def test_post_request_no_body():
    """Test that POST request without body does not have Content-Length header."""
    req = Request('POST', 'http://example.com')
    prepared = req.prepare()
    
    print("\nTest 3: POST request without body")
    print("Headers:", dict(prepared.headers))
    print("Has Content-Length:", 'Content-Length' in prepared.headers)
    
    if 'Content-Length' in prepared.headers:
        print("FAIL: POST request without body should not have Content-Length header")
        return False
    else:
        print("PASS: POST request without body does not have Content-Length header")
        return True

def test_get_request_with_body():
    """Test that GET request with body has Content-Length header."""
    req = Request('GET', 'http://example.com', data='test data')
    prepared = req.prepare()
    
    print("\nTest 4: GET request with body")
    print("Headers:", dict(prepared.headers))
    print("Has Content-Length:", 'Content-Length' in prepared.headers)
    
    if 'Content-Length' in prepared.headers:
        print("PASS: GET request with body has Content-Length header")
        print("Content-Length value:", prepared.headers['Content-Length'])
        return True
    else:
        print("FAIL: GET request with body should have Content-Length header")
        return False

if __name__ == '__main__':
    results = []
    results.append(test_get_request_no_content_length())
    results.append(test_post_request_with_body())
    results.append(test_post_request_no_body())
    results.append(test_get_request_with_body())
    
    print("\n" + "="*50)
    print("Results: %d/%d tests passed" % (sum(results), len(results)))
    
    if all(results):
        print("All tests passed!")
        sys.exit(0)
    else:
        print("Some tests failed!")
        sys.exit(1)
