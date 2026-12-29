package com.jk.explore.problems.leetcode.p0468.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ValidateIPAddressTest {

    private final ValidateIPAddress solution = new ValidateIPAddress();

    @Test
    void examples() {
        assertEquals("IPv4", solution.validIPAddress("172.16.254.1"));
        assertEquals("IPv6", solution.validIPAddress("2001:0db8:85a3:0:0:8A2E:0370:7334"));
        assertEquals("Neither", solution.validIPAddress("256.256.256.256"));
        assertEquals("Neither", solution.validIPAddress("192.168.01.1"));
        assertEquals("Neither", solution.validIPAddress("1.1.1.1."));
        assertEquals("Neither", solution.validIPAddress("2001:0db8:85a3::8A2E:037j:7334"));
        assertEquals("Neither", solution.validIPAddress("02001:0db8:85a3:0000:0000:8a2e:0370:7334"));
        assertEquals("IPv4", solution.validIPAddress("0.0.0.0"));
    }
}
