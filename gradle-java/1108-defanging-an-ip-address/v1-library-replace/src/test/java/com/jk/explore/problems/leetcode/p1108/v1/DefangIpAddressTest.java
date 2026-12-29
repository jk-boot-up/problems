package com.jk.explore.problems.leetcode.p1108.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DefangIpAddressTest {

    private final DefangIpAddress solution = new DefangIpAddress();

    @Test
    void examples() {
        assertEquals("1[.]1[.]1[.]1", solution.defangIPaddr("1.1.1.1"));
        assertEquals("255[.]100[.]50[.]0", solution.defangIPaddr("255.100.50.0"));
    }
}
