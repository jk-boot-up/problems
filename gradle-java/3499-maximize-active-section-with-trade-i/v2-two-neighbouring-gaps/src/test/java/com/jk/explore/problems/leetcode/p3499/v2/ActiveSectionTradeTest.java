package com.jk.explore.problems.leetcode.p3499.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ActiveSectionTradeTest {

    private final ActiveSectionTrade solution = new ActiveSectionTrade();

    @Test
    void examples() {
        assertEquals(1, solution.maxActiveSectionsAfterTrade("01"));
        assertEquals(4, solution.maxActiveSectionsAfterTrade("0100"));
        assertEquals(7, solution.maxActiveSectionsAfterTrade("1000100"));
        assertEquals(4, solution.maxActiveSectionsAfterTrade("01010"));
        assertEquals(0, solution.maxActiveSectionsAfterTrade("000"));
    }
}
