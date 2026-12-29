package com.jk.explore.problems.leetcode.p0420.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class StrongPasswordTest {

    private final StrongPassword solution = new StrongPassword();

    @Test
    void examples() {
        assertEquals(5, solution.strongPasswordChecker("a"));
        assertEquals(3, solution.strongPasswordChecker("aA1"));
        assertEquals(0, solution.strongPasswordChecker("1337C0d3"));
        assertEquals(2, solution.strongPasswordChecker("aaa111"));
        assertEquals(8, solution.strongPasswordChecker("bbaaaaaaaaaaaaaaacccccc"));
    }
}
