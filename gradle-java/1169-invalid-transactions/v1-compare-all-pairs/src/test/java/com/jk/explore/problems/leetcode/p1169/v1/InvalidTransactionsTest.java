package com.jk.explore.problems.leetcode.p1169.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class InvalidTransactionsTest {

    private final InvalidTransactions solution = new InvalidTransactions();

    private List<String> solve(String... t) {
        List<String> out = new ArrayList<>(solution.invalidTransactions(t));
        Collections.sort(out);
        return out;
    }

    @Test
    void examples() {
        assertEquals(List.of("alice,20,800,mtv", "alice,50,100,beijing"), solve("alice,20,800,mtv", "alice,50,100,beijing"));
        assertEquals(List.of("alice,50,1200,mtv"), solve("alice,20,800,mtv", "alice,50,1200,mtv"));
        assertEquals(List.of("bob,50,1200,mtv"), solve("alice,20,800,mtv", "bob,50,1200,mtv"));
        assertEquals(List.of(), solve("a,0,10,x", "a,61,10,y"));
        assertEquals(List.of("a,0,10,x", "a,0,10,x", "a,60,10,y"), solve("a,0,10,x", "a,60,10,y", "a,0,10,x"));
    }
}
