package com.jk.explore.problems.twonumbers.sum;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

public class TwoNumbersSum2Test {

    @Test
    public void addTwoNumbers() {
        assertEquals("708", add(new int[] {2, 4, 3}, new int[] {5, 6, 4}));
        assertEquals("001", add(new int[] {1}, new int[] {9, 9}));
        assertEquals("0001", add(new int[] {9, 9, 9}, new int[] {1}));
        assertEquals("0", add(new int[] {0}, new int[] {0}));
    }

    private String add(int[] first, int[] second) {
        StringBuilder digits = new StringBuilder();
        for(Node node = new TwoNumbersSum2().addTwoNumbers(list(first), list(second)); node != null; node = node.next) {
            digits.append(node.value);
        }
        return digits.toString();
    }

    private Node list(int[] digits) {
        Node head = null;
        for(int i = digits.length - 1; i >= 0; i--) {
            head = new Node(digits[i], head);
        }
        return head;
    }
}
