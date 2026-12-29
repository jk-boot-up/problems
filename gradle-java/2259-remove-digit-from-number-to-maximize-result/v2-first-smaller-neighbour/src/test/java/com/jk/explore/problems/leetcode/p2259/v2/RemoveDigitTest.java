package com.jk.explore.problems.leetcode.p2259.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RemoveDigitTest {

    private final RemoveDigit solution = new RemoveDigit();

    @Test
    void examples() {
        assertEquals("12", solution.removeDigit("123", '3'));
        assertEquals("231", solution.removeDigit("1231", '1'));
        assertEquals("51", solution.removeDigit("551", '5'));
        assertEquals("7353", solution.removeDigit("73535", '5'));
    }
}
