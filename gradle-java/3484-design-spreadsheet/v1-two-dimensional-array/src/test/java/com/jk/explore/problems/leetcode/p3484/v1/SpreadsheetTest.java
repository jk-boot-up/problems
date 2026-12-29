package com.jk.explore.problems.leetcode.p3484.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SpreadsheetTest {

    @Test
    void examples() {
        Spreadsheet s = new Spreadsheet(3);
        assertEquals(12, s.getValue("=5+7"));
        s.setCell("A1", 10);
        assertEquals(16, s.getValue("=A1+6"));
        s.setCell("B2", 15);
        assertEquals(25, s.getValue("=A1+B2"));
        s.resetCell("A1");
        assertEquals(15, s.getValue("=A1+B2"));
        assertEquals(0, s.getValue("=C3+Z1"));
    }
}
