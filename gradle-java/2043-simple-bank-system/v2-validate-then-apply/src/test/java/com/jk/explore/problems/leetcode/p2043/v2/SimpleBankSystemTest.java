package com.jk.explore.problems.leetcode.p2043.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SimpleBankSystemTest {

    @Test
    void examples() {
        SimpleBankSystem bank = new SimpleBankSystem(new long[]{10, 100, 20, 50, 30});
        assertTrue(bank.withdraw(3, 10));
        assertTrue(bank.transfer(5, 1, 20));
        assertTrue(bank.deposit(5, 20));
        assertFalse(bank.transfer(3, 4, 15));
        assertFalse(bank.withdraw(10, 50));
        assertFalse(bank.transfer(2, 9, 100));
        assertTrue(bank.withdraw(2, 100));
    }
}
