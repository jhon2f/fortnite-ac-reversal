# Devirtualized pseudocode — chain bdll_1803c625a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c625a` |
| seed | `0x49cefe55caf8eb1c` |
| insns_emulated | `4000` |
| expected_insns | `1313` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa885160234277cfb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2065 |
| raw mem_writes | 5654 |
| stmts after lifting | 4419 |
| constant-only writes before fold | 2614 |
| constant-only writes after fold  | 2614 |
| byte-stores coalesced | 223 |
| stmts killed by DCE | 1840 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa885160234277cfd
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v4126 ^ v2057)
    t4 = (v5993 * v4317)
    t5 = (v5999 >> 0x1e)
    t6 = zext<?>(v6008)
    t7 = zext<?>(v6015)
    t8 = concat(0x0, ((v6032 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v6040)
   t10 = zext<?>(v6045)
   t11 = concat(0x60b217d0e9c7e8, ((v6051 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v6055)
   t13 = concat(extract<63:8>(v6056), (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0)))
   t14 = zext<?>(v6076)
   t15 = zext<?>(v6081)
   t16 = concat(0x0, (((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v6129)
   t18 = zext<?>(v6132)
   t19 = zext<?>(v6142)
   t20 = zext<?>(v6151)
   t21 = concat(extract<63:8>(v6046), (((~(v6161) & ~(v6165)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v6169)
   t23 = concat(extract<63:8>(v6170), ((((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0) | (((~(v6161) & ~(v6165)) == 1) ? 0x1 : 0x0)))
   t24 = concat(0x0, ((v6202 == 0) ? 0x1 : 0x0))
   t25 = zext<?>(v6206)
   t26 = zext<?>(v6217)
   t27 = concat(extract<63:8>(v6218), ((v6231 == 0) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v6170), ((v6231 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v6237)
   t30 = concat(extract<63:8>(v6238), (((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)))
   t31 = concat(extract<63:8>(v6238), ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0)))
   t32 = zext<?>(v6254)
   t33 = zext<?>(v6262)
   t34 = zext<?>(v6271)
   t35 = zext<?>(v6274)
   t36 = zext<?>(v6284)
   t37 = concat(0x0, (((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6320)
   t39 = zext<?>(v6323)
   t40 = concat(extract<63:8>(v6324), ((v6337 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v6341)
   t42 = zext<?>(v6350)
   t43 = zext<?>(v6359)
   t44 = zext<?>(v6368)
   t45 = concat(extract<63:8>(v6369), ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))
   t46 = concat(0x0, (((~(v6387) & ~(v6391)) == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v6395)
   t48 = zext<?>(v6406)
   t49 = zext<?>(v6414)
   t50 = zext<?>(v6434)
   t51 = concat(extract<63:8>(v6407), (((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0))
   t52 = concat(extract<63:8>(v6407), ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0))))
   t53 = concat(extract<63:8>(v6435), (((~(v6461) & ~(v6465)) == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, ((((~(v6387) & ~(v6391)) == 1) ? 0x1 : 0x0) | (((~(v6461) & ~(v6465)) == 1) ? 0x1 : 0x0)))
   t55 = concat(extract<63:8>(v6170), (((((~(v6098) & ~(v6102)) == 1) ? 0x1 : 0x0) | (((~(v6161) & ~(v6165)) == 1) ? 0x1 : 0x0)) - ((((~(v6387) & ~(v6391)) == 1) ? 0x1 : 0x0) | (((~(v6461) & ~(v6465)) == 1) ? 0x1 : 0x0))))
   t56 = (v6396 << 0x1e)
   t57 = (v6285 | v6497)
   t58 = (v6511 & v6504)
   t59 = (v5995 >> 0x3c)
   t60 = concat(extract<63:8>(v6522), (extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))))
   t61 = zext<?>(v6550)
   t62 = concat(extract<63:8>(v6551), (extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))))
   t63 = concat(extract<63:8>(v6551), ((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))))
   t64 = zext<?>(v6576)
   t65 = (v6577 << 0x3c)
   t66 = (v6513 | v6579)
   t67 = (v6595 ^ v6593)
   t68 = (v6597 * v6593)
   t69 = (v6608 >> 0x3c)
   t70 = (v6617 >> 0x20)
   t71 = (v6619 >> (zext<64>(extract<7:0>(v6610)) & 0x3f))
   t72 = (v6626 ^ v6604)
   t73 = (v6642 ^ v6640)
   t74 = (v6644 * v6640)
   t75 = (v6655 >> 0x3c)
   t76 = (v6664 >> 0x20)
   t77 = (v6666 >> (zext<64>(extract<7:0>(v6657)) & 0x3f))
   t78 = (v6633 * v6593)
   t79 = (v6673 ^ v6651)
   t80 = (v6684 * v6640)
   t81 = (v6691 ^ v6680)
   t82 = (v6704 ^ v6702)
   t83 = (v6706 * v6702)
   t84 = (v6717 >> 0x3c)
   t85 = (v6726 >> 0x20)
   t86 = (v6728 >> (zext<64>(extract<7:0>(v6719)) & 0x3f))
   t87 = (v6742 ^ v6695)
   t88 = (v6735 ^ v6713)
   t89 = (v6751 * v6702)
   t90 = (v6758 ^ v6680)
   t91 = (v6769 ^ v6762)
   t92 = (v6771 | v6744)
   t93 = (v6586 ^ v6785)
   t94 = (v6787 * v6785)
   t95 = (v6798 >> 0x3c)
   t96 = (v6807 >> 0x20)
   t97 = (v6809 >> (zext<64>(extract<7:0>(v6800)) & 0x3f))
   t98 = (v6816 ^ v6794)
   t99 = (v6823 * v6785)
  t100 = (v6830 ^ v6680)
  t101 = (v6841 ^ v6834)
  t102 = zext<?>(v6850)
  t103 = concat(extract<63:8>(v6851), (((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8))
  t104 = concat(extract<63:8>(v6851), ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3))
  t105 = (v6520 >> 0x3f)
  t106 = zext<?>(v6874)
  t107 = concat(extract<63:8>(v6875), ((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8))
  t108 = concat(extract<63:8>(v6875), (((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))
  t109 = concat(extract<63:8>(v6867), (extract<7:0>(v6867) ^ (((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3)))
  t110 = zext<?>(v6898)
  t111 = concat(extract<63:8>(v6899), ((((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3)))
  t112 = concat(extract<63:8>(v6899), (((((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3)) & (extract<7:0>(v6867) ^ (((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))))
  t113 = concat(extract<63:8>(v6899), ((((((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3)) & (extract<7:0>(v6867) ^ (((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3)))
  t114 = (v6843 | v6778)
  t115 = concat(extract<63:8>(v6899), ~(((((((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3)) & (extract<7:0>(v6867) ^ (((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3))))
  t116 = concat(extract<63:8>(v6922), ((v6927 == 0) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v6922), (((v6927 == 0) ? 0x1 : 0x0) & ~(((((((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3) ^ ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3)) & (extract<7:0>(v6867) ^ (((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) & 0x8) >> 0x3))) ^ ((((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))) & 0x8) >> 0x3)))))
  t118 = zext<?>(v6962)
  t119 = (v7053 * v7055)
  t120 = concat(extract<63:8>(v6899), 0x1)
  t121 = (v7181 * v7175)
  t122 = (v7183 + v7057)
  t123 = (v7055 * v7179)
  t124 = (v7175 * v7051)
  t125 = (v7199 + v7195)
  t126 = (v7275 * v7277)
  t127 = (v7305 * v7277)
  t128 = (v7307 + v4218)
  t129 = (v7277 * v7289)
  t130 = (v7297 + v7345)
  t131 = (v7335 - v7345)
  t132 = (v7327 - v7345)
  t133 = (v7349 + v7377)
  t134 = (v7365 - v7377)
  t135 = (v7357 - v7377)
  t136 = concat(extract<63:8>(v7265), 0x1)
  t137 = (v7580 * v7491)
  t138 = (v7620 - v7616)
  t139 = (v7671 - v7673)
  t140 = (v7683 + v7673)
  t141 = (v7695 * v7687)
  t142 = (v7697 - v7669)
  t143 = (v7720 - v7669)
  t144 = (v7749 * v7669)
  t145 = (v7755 * v7669)
  t146 = (v7751 - v7779)
  t147 = (v7757 - v7779)
  t148 = -(v7779)
  t149 = (v7775 + v7811)
  t150 = (v7761 + v7815)
  t151 = (v7763 - v7815)
  t152 = (v7787 - v7811)
  t153 = (v7795 - v7811)
  t154 = (v8030 * v8032)
  t155 = (v8079 << 0x1e)
  t156 = (v8088 | v8081)
  t157 = concat(extract<63:8>(v6522), ((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) + v6494))
  t158 = (v8107 & v8090)
  t159 = zext<?>(v8117)
  t160 = (v8118 << 0x3c)
  t161 = (v8109 | v8120)
  t162 = (v8134 * v8127)
  t163 = (v8140 - v8077)
  t164 = -(v8298)
  t165 = (v8310 + v8298)
  t166 = (v8298 & 0xffffffffffffff00)
  t167 = (v8340 | v8338)
  t168 = (v8349 * v8342)
  t169 = (v8351 - v8329)
  t170 = (v8310 + v8365)
  t171 = (v8365 + v8329)
  t172 = (v8300 - v8369)
  t173 = -(v8399)
  t174 = (v8446 * v8448)
  t175 = zext<?>(v9723)
  t176 = (v9975 + v9828)
  t177 = (v9562 - v10033)
  t178 = (v10049 + v10041)
  t179 = (v10068 - v10033)
  t180 = (v10070 + v10061)
  t181 = (v10078 - v10101)
  t182 = (v10113 + v10105)
  t183 = (v10051 - v10101)
  t184 = (v10101 + v10033)
  t185 = (v10123 - v10150)
  t186 = (v10131 + v10150)
  t187 = -(v10671)
  t188 = (v10681 + v10671)
  t189 = (v12385 - v12383)
  t190 = (v12428 - v12383)
  t191 = (v12430 - v12424)
  t192 = (v12424 + v12383)
  t193 = (v12456 + v12464)
  t194 = -(v12464)
  t195 = zext<?>(v12553)
  t196 = zext<?>(v12561)
  t197 = zext<?>(v12612)
  t198 = (v12627 >> 0x18)
  t199 = zext<?>(v12654)
  t200 = zext<?>(v12657)
  t201 = concat(0x0, (((~(v12674) & ~(v12678)) == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, (((~(v12691) & ~(v12695)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v12699)
  t204 = zext<?>(v12710)
  t205 = zext<?>(v12718)
  t206 = zext<?>(v12727)
  t207 = zext<?>(v12736)
  t208 = (v12728 << 0x18)
  t209 = (v12551 >> 0x30)
  t210 = zext<?>(v12776)
  t211 = concat(0x0, (((~(v12793) & ~(v12797)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v12801)
  t213 = concat(0x0, ((v12822 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v12826)
  t215 = zext<?>(v12834)
  t216 = concat(0x0, (((~(v12851) & ~(v12855)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v12859)
  t218 = zext<?>(v12868)
  t219 = concat(0x0, ((v12889 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v12893)
  t221 = zext<?>(v12901)
  t222 = zext<?>(v12909)
  t223 = zext<?>(v12918)
  t224 = zext<?>(v12927)
  t225 = zext<?>(v12936)
  t226 = (v12945 & v12751)
  t227 = (v12937 << 0x30)
  t228 = (v12947 | v12954)
  t229 = (v13027 - v12961)
  t230 = (v12961 - v12758)
  t231 = (v12758 + v13070)
  t232 = -(v13070)
  t233 = (v13106 - v13104)
  t234 = (v13126 - v13104)
  t235 = (v13133 - v13120)
  t236 = (v13149 + v13141)
  t237 = (v13108 - v13120)
  t238 = (v13120 + v13104)
  t239 = (v13167 + v13175)
  t240 = (v13159 - v13175)
  t241 = (v13213 - v13215)
  t242 = (v13237 - v13239)
  t243 = (v13255 - v13239)
  t244 = (v13239 + v13251)
  t245 = (v13257 - v13251)
  t246 = (v13241 - v13251)
  t247 = (v13265 + v13289)
  t248 = (v13281 - v13289)
  t249 = concat(extract<63:8>(v13229), 0x1)
  t250 = (v13457 * v9828)
  t251 = zext<?>(v13484)
  t252 = (v13480 - v13485)
  t253 = (v13536 + v13485)
  t254 = zext<?>(v13917)
  t255 = zext<?>(v13944)
  t256 = zext<?>(v13965)
  t257 = concat(extract<63:8>(v14378), 0x1)
  t258 = (v14350 * v14536)
  t259 = (v14542 >> 0x20)
  t260 = (v14551 >> 0x3c)
  t261 = (v14544 >> (zext<64>(extract<7:0>(v14553)) & 0x3f))
  t262 = (v14560 ^ v14538)
  t263 = (v14567 * v14536)
  t264 = (v14574 ^ v14526)
  t265 = (v14534 << 0x3a)
  t266 = (v14585 | v14530)
  t267 = (0x23e0 + v14592)
  t268 = (v14615 * v14578)
  t269 = (v14621 ^ v14526)
  t270 = (v14623 ^ v14617)
  t271 = (v14637 * v14578)
  t272 = (v14643 - v14639)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2048)
  t295 = extract<55:48>(v2048)
  t296 = extract<47:40>(v2048)
  t297 = extract<39:32>(v2048)
  t298 = extract<31:24>(v2048)
  t299 = extract<23:16>(v2048)
  t300 = extract<15:8>(v2048)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2054)
  t316 = extract<55:48>(v2054)
  t317 = extract<47:40>(v2054)
  t318 = extract<39:32>(v2054)
  t319 = extract<31:24>(v2054)
  t320 = extract<23:16>(v2054)
  t321 = extract<15:8>(v2054)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2247)
  t330 = extract<55:48>(v2247)
  t331 = extract<47:40>(v2247)
  t332 = extract<39:32>(v2247)
  t333 = extract<31:24>(v2247)
  t334 = extract<23:16>(v2247)
  t335 = extract<15:8>(v2247)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2053)
  t344 = extract<55:48>(v2053)
  t345 = extract<47:40>(v2053)
  t346 = extract<39:32>(v2053)
  t347 = extract<31:24>(v2053)
  t348 = extract<23:16>(v2053)
  t349 = extract<15:8>(v2053)
  t350 = extract<63:56>(v2057)
  t351 = extract<55:48>(v2057)
  t352 = extract<47:40>(v2057)
  t353 = extract<39:32>(v2057)
  t354 = extract<31:24>(v2057)
  t355 = extract<23:16>(v2057)
  t356 = extract<15:8>(v2057)
  t357 = extract<63:56>(v4218)
  t358 = extract<55:48>(v4218)
  t359 = extract<47:40>(v4218)
  t360 = extract<39:32>(v4218)
  t361 = extract<31:24>(v4218)
  t362 = extract<23:16>(v4218)
  t363 = extract<15:8>(v4218)
  t364 = extract<63:56>(v4278)
  t365 = extract<55:48>(v4278)
  t366 = extract<47:40>(v4278)
  t367 = extract<39:32>(v4278)
  t368 = extract<31:24>(v4278)
  t369 = extract<23:16>(v4278)
  t370 = extract<15:8>(v4278)
  t371 = extract<63:56>(v4291)
  t372 = extract<55:48>(v4291)
  t373 = extract<47:40>(v4291)
  t374 = extract<39:32>(v4291)
  t375 = extract<31:24>(v4291)
  t376 = extract<23:16>(v4291)
  t377 = extract<15:8>(v4291)
  t378 = extract<63:56>(v4304)
  t379 = extract<55:48>(v4304)
  t380 = extract<47:40>(v4304)
  t381 = extract<39:32>(v4304)
  t382 = extract<31:24>(v4304)
  t383 = extract<23:16>(v4304)
  t384 = extract<15:8>(v4304)
  t385 = extract<63:56>(v4317)
  t386 = extract<55:48>(v4317)
  t387 = extract<47:40>(v4317)
  t388 = extract<39:32>(v4317)
  t389 = extract<31:24>(v4317)
  t390 = extract<23:16>(v4317)
  t391 = extract<15:8>(v4317)
  t392 = extract<63:56>(v4343)
  t393 = extract<55:48>(v4343)
  t394 = extract<47:40>(v4343)
  t395 = extract<39:32>(v4343)
  t396 = extract<31:24>(v4343)
  t397 = extract<23:16>(v4343)
  t398 = extract<15:8>(v4343)
  t399 = extract<63:56>(v4356)
  t400 = extract<55:48>(v4356)
  t401 = extract<47:40>(v4356)
  t402 = extract<39:32>(v4356)
  t403 = extract<31:24>(v4356)
  t404 = extract<23:16>(v4356)
  t405 = extract<15:8>(v4356)
  t406 = extract<63:56>(v4369)
  t407 = extract<55:48>(v4369)
  t408 = extract<47:40>(v4369)
  t409 = extract<39:32>(v4369)
  t410 = extract<31:24>(v4369)
  t411 = extract<23:16>(v4369)
  t412 = extract<15:8>(v4369)
  t413 = extract<63:56>(v4382)
  t414 = extract<55:48>(v4382)
  t415 = extract<47:40>(v4382)
  t416 = extract<39:32>(v4382)
  t417 = extract<31:24>(v4382)
  t418 = extract<23:16>(v4382)
  t419 = extract<15:8>(v4382)
  t420 = extract<31:0>((0x3f + v5995))
  t421 = (v6008 & 0x3fffffff)
  t422 = (v6015 - 0x3f)
  t423 = extract<31:0>((v6038 + v6001))
  t424 = (v6040 & 0x3fffffff)
  t425 = extract<31:0>(v6038)
  t426 = extract<63:56>(v6056)
  t427 = extract<55:48>(v6056)
  t428 = extract<47:40>(v6056)
  t429 = extract<39:32>(v6056)
  t430 = extract<31:0>((v5995 + v6011))
  t431 = (v6076 & 0x3fffffff)
  t432 = (v6015 - v6081)
  t433 = extract<31:0>((v6104 + v6041))
  t434 = (v6129 - 0x1)
  t435 = (v6040 + extract<31:0>(v6104))
  t436 = (v6132 & 0x3fffffff)
  t437 = (v6045 - v6151)
  t438 = extract<31:0>(v6104)
  t439 = extract<63:56>(v6170)
  t440 = extract<55:48>(v6170)
  t441 = extract<47:40>(v6170)
  t442 = extract<39:32>(v6170)
  t443 = (extract<31:0>(v5995) & 0x3fffffff)
  t444 = (extract<31:0>(v6001) + extract<31:0>(v6204))
  t445 = -(v6206)
  t446 = (v6217 & 0x3fffffff)
  t447 = extract<31:0>(v6204)
  t448 = (v6008 | 0x3fffffc0)
  t449 = (v6076 - v6254)
  t450 = ~(v6254)
  t451 = (v6262 & 0x3fffffff)
  t452 = (v6271 & 0xff)
  t453 = (v6274 - v6284)
  t454 = extract<63:56>(v6275)
  t455 = extract<55:48>(v6275)
  t456 = extract<47:40>(v6275)
  t457 = extract<39:32>(v6275)
  t458 = extract<31:24>(v6274)
  t459 = extract<23:16>(v6274)
  t460 = extract<15:8>(v6274)
  t461 = extract<31:0>(v6318)
  t462 = (v6320 - v6206)
  t463 = (v6323 & 0x3fffffff)
  t464 = (extract<31:0>(v6038) + extract<31:0>(v6104))
  t465 = (v6341 - extract<31:0>(v6204))
  t466 = (v6350 + extract<31:0>(v6318))
  t467 = (v6274 - v6081)
  t468 = (v6359 - extract<31:0>(v6393))
  t469 = (v6395 & 0x3fffffff)
  t470 = (v6142 - extract<31:0>(v6393))
  t471 = extract<63:56>(v6415)
  t472 = extract<55:48>(v6415)
  t473 = extract<47:40>(v6415)
  t474 = extract<39:32>(v6415)
  t475 = extract<31:24>(v6414)
  t476 = extract<23:16>(v6414)
  t477 = extract<15:8>(v6414)
  t478 = (0x3fffffff & v6414)
  t479 = (v6434 - v6406)
  t480 = (v6434 - v6151)
  t481 = extract<63:56>(v6522)
  t482 = extract<55:48>(v6522)
  t483 = extract<47:40>(v6522)
  t484 = extract<39:32>(v6522)
  t485 = extract<31:24>(v6522)
  t486 = extract<23:16>(v6522)
  t487 = extract<15:8>(v6522)
  t488 = (extract<31:0>(v6529) + extract<31:0>(v6478))
  t489 = ((extract<7:0>(v6550) - ((((v6202 == 0) ? 0x1 : 0x0) & ((v6231 == 1) ? 0x1 : 0x0)) | ((v6231 == 0) ? 0x1 : 0x0))) + ((((~(v6444) & ~(v6448)) == 1) ? 0x1 : 0x0) | ((((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0))))
  t490 = zext<?>(v6575)
  t491 = extract<31:0>(v6567)
  t492 = extract<31:0>(v6531)
  t493 = extract<31:0>(v6884)
  t494 = zext<?>(v6961)
  t495 = extract<63:56>(v7265)
  t496 = extract<55:48>(v7265)
  t497 = extract<47:40>(v7265)
  t498 = extract<39:32>(v7265)
  t499 = extract<31:24>(v7265)
  t500 = extract<23:16>(v7265)
  t501 = extract<15:8>(v7265)
  t502 = extract<63:56>(v7483)
  t503 = extract<55:48>(v7483)
  t504 = extract<47:40>(v7483)
  t505 = extract<39:32>(v7483)
  t506 = extract<31:24>(v7483)
  t507 = extract<23:16>(v7483)
  t508 = extract<15:8>(v7483)
  t509 = extract<63:56>(v7650)
  t510 = extract<55:48>(v7650)
  t511 = extract<47:40>(v7650)
  t512 = extract<39:32>(v7650)
  t513 = extract<31:24>(v7650)
  t514 = extract<23:16>(v7650)
  t515 = extract<15:8>(v7650)
  t516 = extract<63:56>(v7911)
  t517 = extract<55:48>(v7911)
  t518 = extract<47:40>(v7911)
  t519 = extract<39:32>(v7911)
  t520 = extract<31:24>(v7911)
  t521 = extract<23:16>(v7911)
  t522 = extract<15:8>(v7911)
  t523 = extract<63:56>(v8042)
  t524 = extract<55:48>(v8042)
  t525 = extract<47:40>(v8042)
  t526 = extract<39:32>(v8042)
  t527 = extract<31:24>(v8042)
  t528 = extract<23:16>(v8042)
  t529 = extract<15:8>(v8042)
  t530 = ((extract<7:0>(v6522) + (((v6032 == 1) ? 0x1 : 0x0) & ((v6051 == 1) ? 0x1 : 0x0))) + v6494)
  t531 = zext<?>(v8116)
  t532 = extract<63:56>(v8168)
  t533 = extract<55:48>(v8168)
  t534 = extract<47:40>(v8168)
  t535 = extract<39:32>(v8168)
  t536 = extract<31:24>(v8168)
  t537 = extract<23:16>(v8168)
  t538 = extract<15:8>(v8168)
  t539 = extract<63:56>(v8427)
  t540 = extract<55:48>(v8427)
  t541 = extract<47:40>(v8427)
  t542 = extract<39:32>(v8427)
  t543 = extract<31:24>(v8427)
  t544 = extract<23:16>(v8427)
  t545 = extract<15:8>(v8427)
  t546 = extract<63:56>(v8458)
  t547 = extract<55:48>(v8458)
  t548 = extract<47:40>(v8458)
  t549 = extract<39:32>(v8458)
  t550 = extract<31:24>(v8458)
  t551 = extract<23:16>(v8458)
  t552 = extract<15:8>(v8458)
  t553 = extract<63:56>(v9509)
  t554 = extract<55:48>(v9509)
  t555 = extract<47:40>(v9509)
  t556 = extract<39:32>(v9509)
  t557 = extract<31:24>(v9509)
  t558 = extract<23:16>(v9509)
  t559 = extract<15:8>(v9509)
  t560 = extract<31:0>(v7265)
  t561 = extract<63:56>(v9724)
  t562 = extract<55:48>(v9724)
  t563 = extract<47:40>(v9724)
  t564 = extract<39:32>(v9724)
  t565 = extract<63:56>(v9737)
  t566 = extract<55:48>(v9737)
  t567 = extract<47:40>(v9737)
  t568 = extract<39:32>(v9737)
  t569 = extract<31:24>(v9737)
  t570 = extract<23:16>(v9737)
  t571 = extract<15:8>(v9737)
  t572 = extract<63:56>(v9763)
  t573 = extract<55:48>(v9763)
  t574 = extract<47:40>(v9763)
  t575 = extract<39:32>(v9763)
  t576 = extract<31:24>(v9763)
  t577 = extract<23:16>(v9763)
  t578 = extract<15:8>(v9763)
  t579 = extract<63:56>(v9776)
  t580 = extract<55:48>(v9776)
  t581 = extract<47:40>(v9776)
  t582 = extract<39:32>(v9776)
  t583 = extract<31:24>(v9776)
  t584 = extract<23:16>(v9776)
  t585 = extract<15:8>(v9776)
  t586 = extract<63:56>(v9789)
  t587 = extract<55:48>(v9789)
  t588 = extract<47:40>(v9789)
  t589 = extract<39:32>(v9789)
  t590 = extract<31:24>(v9789)
  t591 = extract<23:16>(v9789)
  t592 = extract<15:8>(v9789)
  t593 = extract<63:56>(v9802)
  t594 = extract<55:48>(v9802)
  t595 = extract<47:40>(v9802)
  t596 = extract<39:32>(v9802)
  t597 = extract<31:24>(v9802)
  t598 = extract<23:16>(v9802)
  t599 = extract<15:8>(v9802)
  t600 = extract<63:56>(v9815)
  t601 = extract<55:48>(v9815)
  t602 = extract<47:40>(v9815)
  t603 = extract<39:32>(v9815)
  t604 = extract<31:24>(v9815)
  t605 = extract<23:16>(v9815)
  t606 = extract<15:8>(v9815)
  t607 = extract<63:56>(v9828)
  t608 = extract<55:48>(v9828)
  t609 = extract<47:40>(v9828)
  t610 = extract<39:32>(v9828)
  t611 = extract<31:24>(v9828)
  t612 = extract<23:16>(v9828)
  t613 = extract<15:8>(v9828)
  t614 = extract<63:56>(v9854)
  t615 = extract<55:48>(v9854)
  t616 = extract<47:40>(v9854)
  t617 = extract<39:32>(v9854)
  t618 = extract<31:24>(v9854)
  t619 = extract<23:16>(v9854)
  t620 = extract<15:8>(v9854)
  t621 = extract<63:56>(v9867)
  t622 = extract<55:48>(v9867)
  t623 = extract<47:40>(v9867)
  t624 = extract<39:32>(v9867)
  t625 = extract<31:24>(v9867)
  t626 = extract<23:16>(v9867)
  t627 = extract<15:8>(v9867)
  t628 = extract<63:56>(v9893)
  t629 = extract<55:48>(v9893)
  t630 = extract<47:40>(v9893)
  t631 = extract<39:32>(v9893)
  t632 = extract<31:24>(v9893)
  t633 = extract<23:16>(v9893)
  t634 = extract<15:8>(v9893)
  t635 = extract<63:56>(v10685)
  t636 = extract<55:48>(v10685)
  t637 = extract<47:40>(v10685)
  t638 = extract<39:32>(v10685)
  t639 = extract<31:24>(v10685)
  t640 = extract<23:16>(v10685)
  t641 = extract<15:8>(v10685)
  t642 = extract<63:56>(v12528)
  t643 = extract<55:48>(v12528)
  t644 = extract<47:40>(v12528)
  t645 = extract<39:32>(v12528)
  t646 = extract<31:24>(v12528)
  t647 = extract<23:16>(v12528)
  t648 = extract<15:8>(v12528)
  t649 = extract<31:0>(v12551)
  t650 = extract<63:56>(v12576)
  t651 = extract<55:48>(v12576)
  t652 = extract<47:40>(v12576)
  t653 = extract<39:32>(v12576)
  t654 = extract<31:24>(v12576)
  t655 = extract<23:16>(v12576)
  t656 = extract<15:8>(v12576)
  t657 = (v12561 & 0xffffff)
  t658 = extract<31:0>(v12629)
  t659 = -(v12612)
  t660 = (v12654 + extract<31:0>(v12680))
  t661 = (v12699 & 0xffffff)
  t662 = (v12699 - v12657)
  t663 = (v12718 - extract<31:0>(v12697))
  t664 = (0xffffff & v12727)
  t665 = extract<31:0>(v12767)
  t666 = -(v12710)
  t667 = (extract<31:0>(v12629) + extract<31:0>(v12680))
  t668 = (v12801 & 0xffffff)
  t669 = (extract<31:0>(v12824) & extract<31:0>(v12680))
  t670 = (v12826 | extract<31:0>(v12799))
  t671 = (v12736 - v12710)
  t672 = (v12657 + extract<31:0>(v12697))
  t673 = -(v12859)
  t674 = (v12868 & 0xffffff)
  t675 = (extract<31:0>(v12891) & extract<31:0>(v12697))
  t676 = (v12893 | extract<31:0>(v12857))
  t677 = (v12901 + v12776)
  t678 = (v12918 + v12834)
  t679 = (v12927 - v12909)
  t680 = extract<63:56>(v13041)
  t681 = extract<55:48>(v13041)
  t682 = extract<47:40>(v13041)
  t683 = extract<39:32>(v13041)
  t684 = extract<31:24>(v13041)
  t685 = extract<23:16>(v13041)
  t686 = extract<15:8>(v13041)
  t687 = extract<63:56>(v13352)
  t688 = extract<55:48>(v13352)
  t689 = extract<47:40>(v13352)
  t690 = extract<39:32>(v13352)
  t691 = extract<31:24>(v13352)
  t692 = extract<23:16>(v13352)
  t693 = extract<15:8>(v13352)
  t694 = extract<63:56>(v13096)
  t695 = extract<55:48>(v13096)
  t696 = extract<47:40>(v13096)
  t697 = extract<39:32>(v13096)
  t698 = extract<31:24>(v13096)
  t699 = extract<23:16>(v13096)
  t700 = extract<15:8>(v13096)
  t701 = extract<63:56>(v13209)
  t702 = extract<55:48>(v13209)
  t703 = extract<47:40>(v13209)
  t704 = extract<39:32>(v13209)
  t705 = extract<31:24>(v13209)
  t706 = extract<23:16>(v13209)
  t707 = extract<15:8>(v13209)
  t708 = extract<63:56>(v13229)
  t709 = extract<55:48>(v13229)
  t710 = extract<47:40>(v13229)
  t711 = extract<39:32>(v13229)
  t712 = extract<31:24>(v13229)
  t713 = extract<23:16>(v13229)
  t714 = extract<15:8>(v13229)
  t715 = extract<63:56>(v13398)
  t716 = extract<55:48>(v13398)
  t717 = extract<47:40>(v13398)
  t718 = extract<39:32>(v13398)
  t719 = extract<31:24>(v13398)
  t720 = extract<23:16>(v13398)
  t721 = extract<15:8>(v13398)
  t722 = extract<63:56>(v13313)
  t723 = extract<55:48>(v13313)
  t724 = extract<47:40>(v13313)
  t725 = extract<39:32>(v13313)
  t726 = extract<31:24>(v13313)
  t727 = extract<23:16>(v13313)
  t728 = extract<15:8>(v13313)
  t729 = extract<63:56>(v13465)
  t730 = extract<55:48>(v13465)
  t731 = extract<47:40>(v13465)
  t732 = extract<39:32>(v13465)
  t733 = extract<31:24>(v13465)
  t734 = extract<23:16>(v13465)
  t735 = extract<15:8>(v13465)
  t736 = (extract<31:0>(v13482) * extract<31:0>(v13480))
  t737 = extract<63:56>(v13540)
  t738 = extract<55:48>(v13540)
  t739 = extract<47:40>(v13540)
  t740 = extract<39:32>(v13540)
  t741 = extract<31:24>(v13540)
  t742 = extract<23:16>(v13540)
  t743 = extract<15:8>(v13540)
  t744 = (v13484 - 0x52efb1d7)
  t745 = (0x195456d2 - v13917)
  t746 = (v13917 + 0x52efb1d7)
  t747 = extract<31:24>(v13965)
  t748 = extract<23:16>(v13965)
  t749 = extract<15:8>(v13965)
  t750 = extract<63:56>(v14366)
  t751 = extract<55:48>(v14366)
  t752 = extract<47:40>(v14366)
  t753 = extract<39:32>(v14366)
  t754 = extract<31:24>(v14366)
  t755 = extract<23:16>(v14366)
  t756 = extract<15:8>(v14366)
  t757 = extract<63:56>(v14370)
  t758 = extract<55:48>(v14370)
  t759 = extract<47:40>(v14370)
  t760 = extract<39:32>(v14370)
  t761 = extract<31:24>(v14370)
  t762 = extract<23:16>(v14370)
  t763 = extract<15:8>(v14370)
  t764 = extract<63:56>(v14390)
  t765 = extract<55:48>(v14390)
  t766 = extract<47:40>(v14390)
  t767 = extract<39:32>(v14390)
  t768 = extract<31:24>(v14390)
  t769 = extract<23:16>(v14390)
  t770 = extract<15:8>(v14390)
  t771 = extract<63:56>(v14386)
  t772 = extract<55:48>(v14386)
  t773 = extract<47:40>(v14386)
  t774 = extract<39:32>(v14386)
  t775 = extract<31:24>(v14386)
  t776 = extract<23:16>(v14386)
  t777 = extract<15:8>(v14386)
  t778 = extract<63:56>(v14344)
  t779 = extract<55:48>(v14344)
  t780 = extract<47:40>(v14344)
  t781 = extract<39:32>(v14344)
  t782 = extract<31:24>(v14344)
  t783 = extract<23:16>(v14344)
  t784 = extract<15:8>(v14344)
  t785 = extract<63:56>(v14400)
  t786 = extract<55:48>(v14400)
  t787 = extract<47:40>(v14400)
  t788 = extract<39:32>(v14400)
  t789 = extract<31:24>(v14400)
  t790 = extract<23:16>(v14400)
  t791 = extract<15:8>(v14400)
  t792 = extract<63:56>(v14378)
  t793 = extract<55:48>(v14378)
  t794 = extract<47:40>(v14378)
  t795 = extract<39:32>(v14378)
  t796 = extract<31:24>(v14378)
  t797 = extract<23:16>(v14378)
  t798 = extract<15:8>(v14378)
  t799 = extract<31:24>(v14372)
  t800 = extract<23:16>(v14372)
  t801 = extract<15:8>(v14372)
  t802 = extract<31:0>(v14372)
  t803 = extract<7:0>(v14372)
  t804 = extract<7:0>(v14639)
  t805 = (0x2 * extract<7:0>(v14639))
  t806 = (0x3 * extract<7:0>(v14639))
  t807 = (0x4 * extract<7:0>(v14639))
  t808 = (0x5 * extract<7:0>(v14639))
  t809 = (0x6 * extract<7:0>(v14639))
  t810 = (0x7 * extract<7:0>(v14639))
  t811 = (0x8 * extract<7:0>(v14639))
  t812 = (0x9 * extract<7:0>(v14639))
  t813 = (0xa * extract<7:0>(v14639))
  t814 = (0xb * extract<7:0>(v14639))
  t815 = (0xc * extract<7:0>(v14639))
  t816 = (0xd * extract<7:0>(v14639))
  t817 = (0xe * extract<7:0>(v14639))
  t818 = (0xf * extract<7:0>(v14639))
  t819 = (0x10 * extract<7:0>(v14639))
  t820 = (0x11 * extract<7:0>(v14639))
  t821 = (0x12 * extract<7:0>(v14639))
  t822 = (0x13 * extract<7:0>(v14639))
  t823 = (0x14 * extract<7:0>(v14639))
  t824 = (0x15 * extract<7:0>(v14639))
  t825 = (0x16 * extract<7:0>(v14639))
  t826 = (0x17 * extract<7:0>(v14639))
  t827 = (0x18 * extract<7:0>(v14639))
  t828 = (0x19 * extract<7:0>(v14639))
  t829 = (0x1a * extract<7:0>(v14639))
  t830 = (0x1b * extract<7:0>(v14639))
  t831 = (0x1c * extract<7:0>(v14639))
  t832 = (0x1d * extract<7:0>(v14639))
  t833 = (0x1e * extract<7:0>(v14639))
  t834 = (0x1f * extract<7:0>(v14639))
  t835 = (0x20 * extract<7:0>(v14639))
  t836 = (0x21 * extract<7:0>(v14639))
  t837 = (0x22 * extract<7:0>(v14639))
  t838 = (0x23 * extract<7:0>(v14639))
  t839 = (0x24 * extract<7:0>(v14639))
  t840 = (0x25 * extract<7:0>(v14639))
  t841 = (0x26 * extract<7:0>(v14639))
  t842 = (0x27 * extract<7:0>(v14639))
  t843 = (0x28 * extract<7:0>(v14639))
  t844 = (0x29 * extract<7:0>(v14639))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021bbd1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181090119: mov rbp, rsp
    rbp = v2809;

    // 0x181090123: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18109012f: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x181090137: mov rdx, qword ptr [r12 + 0x1b0]
    rdx = v2770;

    // 0x181090165: setb r14b
    r14 = t1;

    // 0x18109017f: mov r15, rcx
    r15 = v2918;

    // 0x18109019d: mov rsi, r10
    rsi = v2844;

    // 0x1810901a0: xor rsi, rax
    rsi = v2942;

    // 0x1810901a7: mov rcx, rsi
    rcx = v2953;

    // 0x1810901ae: mov rdi, rsi
    rdi = v2953;

    // 0x1810901d7: mov rsi, r10
    rsi = v2844;

    // 0x1810901da: xor rsi, r9
    rsi = v3014;

    // 0x1810901e1: mov rcx, rsi
    rcx = v3025;

    // 0x1810901e8: mov rax, rsi
    rax = v3025;

    // 0x181090209: mov r11, rax
    r11 = v3071;

    // 0x181090219: sete bl
    rbx = t2;

    // 0x181090229: mov r9, r10
    r9 = v2844;

    // 0x18109022c: mov rax, r10
    rax = v2844;

    // 0x181090236: xor r9, rdi
    r9 = v3100;

    // 0x18109023d: mov rcx, r9
    rcx = v3124;

    // 0x181090244: mov r10, r9
    r10 = v3124;

    // 0x181090258: mov r13, r11
    r13 = v3082;

    // 0x18109027e: mov r9, rax
    r9 = v3104;

    // 0x181090281: xor r9, rdi
    r9 = v3200;

    // 0x181090288: mov rcx, r9
    rcx = v3211;

    // 0x18109028f: mov r10, r9
    r10 = v3211;

    // 0x1810902ce: imul rcx, rax
    rcx = v3308;

    // 0x1810902d9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2831;

    // 0x1810902fd: add r8, rsi
    r8 = v3350;

    // 0x181090348: mov rbx, rsi
    rbx = v3459;

    // 0x181090352: mov rcx, rbx
    rcx = v3472;

    // 0x181090359: mov r10, rbx
    r10 = v3472;

    // 0x181090374: mov r14, rsi
    r14 = v3459;

    // 0x18109037e: mov rcx, r14
    rcx = v3523;

    // 0x181090385: mov r9, r14
    r9 = v3523;

    // 0x18109039c: mov r13, r12
    r13 = v2673;

    // 0x18109039f: mov r12, rsi
    r12 = v3459;

    // 0x1810903a9: mov rcx, r12
    rcx = v3572;

    // 0x1810903b0: mov r14, r12
    r14 = v3572;

    // 0x1810903d2: mov r15, rsi
    r15 = v3459;

    // 0x1810903dc: mov rcx, r15
    rcx = v3634;

    // 0x1810903e3: mov r12, r15
    r12 = v3634;

    // 0x181090433: mov r15, rsi
    r15 = v3459;

    // 0x18109043d: mov rcx, r15
    rcx = v3746;

    // 0x181090444: mov r12, r15
    r12 = v3746;

    // 0x18109047b: mov r15, rsi
    r15 = v3459;

    // 0x181090485: mov rcx, r15
    rcx = v3840;

    // 0x18109048c: mov r14, r15
    r14 = v3840;

    // 0x1810904aa: mov r12, rsi
    r12 = v3459;

    // 0x1810904b4: mov rcx, r12
    rcx = v3898;

    // 0x1810904bb: mov r9, r12
    r9 = v3898;

    // 0x1810904ed: mov r15, rsi
    r15 = v3459;

    // 0x1810904f7: mov rcx, r15
    rcx = v3976;

    // 0x1810904fe: mov r12, r15
    r12 = v3976;

    // 0x181090555: mov r9, rcx
    r9 = v4104;

    // 0x181090562: mov r15, qword ptr [rbp - 0x68]
    r15 = v2846;

    // 0x18109059d: or rdi, r9
    rdi = v4111;

    // 0x1810905a4: mov r14, r9
    r14 = v4111;

    // 0x1810905b5: xor rax, qword ptr [r13 + 0x178]
    rax = t3;

    // 0x1810905d8: add rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x1810905e6: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1810905f1: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x1810905fc: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x181090607: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x181090612: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x18109062e: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x18109063c: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x18109064a: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2247;

    // 0x181090658: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x181090690: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x18109069e: mov rcx, qword ptr [r13 + 0x1a0]
    rcx = v2742;

    // 0x1810906d5: mov rax, qword ptr [rbp - 0x10]
    rax = v2984;

    // 0x1810906dd: mov r13, qword ptr [rbp - 0x40]
    r13 = v3290;

    // 0x1810906e1: imul r9, r13
    r9 = v4502;

    // 0x1810906f1: mov r12, qword ptr [rbp - 0x18]
    r12 = v3367;

    // 0x1810906f9: add rcx, r8
    rcx = v4534;

    // 0x181090729: imul r9, r13
    r9 = v4596;

    // 0x18109073d: add rcx, r8
    rcx = v4626;

    // 0x18109076f: imul rax, r13
    rax = v4686;

    // 0x1810907a6: mov r11, r15
    r11 = v4115;

    // 0x1810907b0: mov rax, rdx
    rax = v3316;

    // 0x1810907b9: mov rcx, rax
    rcx = v4792;

    // 0x1810907d7: mov r8, rsi
    r8 = v3459;

    // 0x1810907e1: mov rcx, r8
    rcx = v4834;

    // 0x1810907e8: mov rdx, r8
    rdx = v4834;

    // 0x181090806: mov r12, qword ptr [rbp - 0x90]
    r12 = v2844;

    // 0x18109080d: mov r8, r12
    r8 = v4883;

    // 0x181090810: xor r8, rdi
    r8 = v4881;

    // 0x181090817: mov rcx, r8
    rcx = v4894;

    // 0x18109081e: mov r10, r8
    r10 = v4894;

    // 0x181090847: mov rdi, r10
    rdi = v4955;

    // 0x181090862: mov rdx, r13
    rdx = v4977;

    // 0x18109086c: imul rdx, rax
    rdx = v4984;

    // 0x181090881: mov r14, r15
    r14 = v4115;

    // 0x18109088f: sub rdx, rcx
    rdx = v4999;

    // 0x18109089f: imul r10, rax
    r10 = v5060;

    // 0x1810908b3: mov r11, r12
    r11 = v4883;

    // 0x1810908b6: xor r11, r8
    r11 = v5088;

    // 0x1810908bd: mov rcx, r11
    rcx = v5099;

    // 0x1810908c4: mov rax, r11
    rax = v5099;

    // 0x1810908ec: mov r8, r12
    r8 = v4883;

    // 0x1810908ef: xor r8, rdi
    r8 = v5149;

    // 0x1810908f6: mov rcx, r8
    rcx = v5160;

    // 0x1810908fd: mov r11, r8
    r11 = v5160;

    // 0x181090928: mov r11, r12
    r11 = v4883;

    // 0x18109092b: xor r11, r8
    r11 = v5216;

    // 0x181090932: mov rcx, r11
    rcx = v5227;

    // 0x181090939: mov rbx, r11
    rbx = v5227;

    // 0x18109095a: mov r8, qword ptr [rbp - 0x88]
    r8 = v4750;

    // 0x181090965: mov r8, qword ptr [rbp - 0x18]
    r8 = v4804;

    // 0x18109097c: imul r13, r8
    r13 = v5319;

    // 0x181090990: mov r8, qword ptr [rbp - 0x40]
    r8 = v3290;

    // 0x18109099b: imul r9, r8
    r9 = v5130;

    // 0x1810909b6: mov r8, r12
    r8 = v4883;

    // 0x1810909b9: xor r8, rdi
    r8 = v5393;

    // 0x1810909c0: mov rcx, r8
    rcx = v5404;

    // 0x1810909c7: mov r14, r8
    r14 = v5404;

    // 0x1810909f7: mov r11, rcx
    r11 = v5485;

    // 0x181090a04: xor r12, r8
    r12 = v5489;

    // 0x181090a0b: mov rcx, r12
    rcx = v5498;

    // 0x181090a12: mov rdi, r12
    rdi = v5498;

    // 0x181090a43: mov rbx, rsi
    rbx = v3459;

    // 0x181090a4d: mov rcx, rbx
    rcx = v5600;

    // 0x181090a54: mov r8, rbx
    r8 = v5600;

    // 0x181090a5b: shr r8, cl
    r8 = v5615;

    // 0x181090a6b: mov r15, rcx
    r15 = v5631;

    // 0x181090a7f: mov rbx, rsi
    rbx = v3459;

    // 0x181090a89: mov rcx, rbx
    rcx = v5663;

    // 0x181090a90: mov rax, rbx
    rax = v5663;

    // 0x181090abb: mov rbx, rsi
    rbx = v3459;

    // 0x181090ac5: mov rcx, rbx
    rcx = v5730;

    // 0x181090acc: mov r14, rbx
    r14 = v5730;

    // 0x181090afe: mov rcx, rsi
    rcx = v5795;

    // 0x181090b05: mov r14, rsi
    r14 = v5795;

    // 0x181090b4c: sub rdx, r15
    rdx = v5903;

    // 0x181090b6e: sub rdx, rcx
    rdx = v5911;

    // 0x181090b93: imul r12, qword ptr [rbp - 0x98]
    r12 = t4;

    // 0x181090b9b: mov r10, r12
    r10 = v5995;

    // 0x181090b9e: shr r10, 0x1e
    r10 = t5;

    // 0x181090ba2: lea edi, [r12 + 0x3f]
    rdi = t6;

    // 0x181090bac: mov ebx, edi
    rbx = t6;

    // 0x181090bae: and ebx, ecx
    rbx = t7;

    // 0x181090bb5: setb al
    rax = t8;

    // 0x181090bb8: lea r13d, [rax + r10]
    r13 = t9;

    // 0x181090bbc: mov esi, r13d
    rsi = t9;

    // 0x181090bbf: and esi, ecx
    rsi = t10;

    // 0x181090bc1: sete dl
    rdx = t11;

    // 0x181090bc4: mov r8d, eax
    r8 = t12;

    // 0x181090bc7: and r8b, dl
    r8 = t13;

    // 0x181090bd1: lea r11d, [r12 + rcx]
    r11 = t14;

    // 0x181090bd5: mov r8d, r11d
    r8 = t14;

    // 0x181090bd8: and r8d, ecx
    r8 = t15;

    // 0x181090be0: seta dl
    rdx = t16;

    // 0x181090be7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4725;

    // 0x181090bf0: lea r9d, [rdx + r13]
    r9 = t17;

    // 0x181090bf4: dec r9d
    r9 = t18;

    // 0x181090bf7: mov r14d, r13d
    r14 = t9;

    // 0x181090bfa: add r14d, edx
    r14 = t19;

    // 0x181090bfd: and r9d, ecx
    r9 = t20;

    // 0x181090c03: seta sil
    rsi = t21;

    // 0x181090c07: mov ebx, edx
    rbx = t22;

    // 0x181090c09: or bl, sil
    rbx = t23;

    // 0x181090c1a: setne r13b
    r13 = t24;

    // 0x181090c1e: add r10d, r13d
    r10 = t25;

    // 0x181090c21: mov esi, r10d
    rsi = t25;

    // 0x181090c24: neg esi
    rsi = t26;

    // 0x181090c2c: setne sil
    rsi = t27;

    // 0x181090c30: sete bl
    rbx = t28;

    // 0x181090c33: mov r15d, r13d
    r15 = t29;

    // 0x181090c36: and r15b, bl
    r15 = t30;

    // 0x181090c39: or r15b, sil
    r15 = t31;

    // 0x181090c3c: or edi, 0x3fffffc0
    rdi = t32;

    // 0x181090c42: sub r11d, edi
    r11 = t33;

    // 0x181090c45: not edi
    rdi = t34;

    // 0x181090c47: and r11d, ecx
    r11 = t35;

    // 0x181090c4f: and edi, esi
    rdi = t36;

    // 0x181090c5a: seta sil
    rsi = t37;

    // 0x181090c5e: mov ebx, esi
    rbx = t38;

    // 0x181090c60: sub ebx, r10d
    rbx = t39;

    // 0x181090c69: sete bl
    rbx = t40;

    // 0x181090c6c: add eax, edx
    rax = t41;

    // 0x181090c6e: sub eax, r13d
    rax = t42;

    // 0x181090c71: add eax, esi
    rax = t43;

    // 0x181090c73: mov edx, esi
    rdx = t44;

    // 0x181090c75: and dl, bl
    rdx = t45;

    // 0x181090c7c: seta bl
    rbx = t46;

    // 0x181090c7f: sub eax, ebx
    rax = t47;

    // 0x181090c81: mov esi, eax
    rsi = t47;

    // 0x181090c83: and esi, ecx
    rsi = t48;

    // 0x181090c85: sub r14d, ebx
    r14 = t49;

    // 0x181090c8f: and ecx, r14d
    rcx = t50;

    // 0x181090c94: seta sil
    rsi = t51;

    // 0x181090c98: or sil, dl
    rsi = t52;

    // 0x181090c9e: seta cl
    rcx = t53;

    // 0x181090ca1: or bl, cl
    rbx = t54;

    // 0x181090ca3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6172;

    // 0x181090ca7: sub cl, bl
    rcx = t55;

    // 0x181090cad: shl rax, 0x1e
    rax = t56;

    // 0x181090cb1: or rdi, rax
    rdi = t57;

    // 0x181090cbe: and rax, rdi
    rax = t58;

    // 0x181090cc1: mov r10, r12
    r10 = v5995;

    // 0x181090cc4: shr r12, 0x3c
    r12 = t59;

    // 0x181090cc8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6058;

    // 0x181090ccf: add r12b, dl
    r12 = t60;

    // 0x181090cd9: add edx, ecx
    rdx = t61;

    // 0x181090cdb: sub dl, r15b
    rdx = t62;

    // 0x181090cde: add dl, sil
    rdx = t63;

    // 0x181090ce1: movzx ecx, dl
    rcx = t64;

    // 0x181090ce4: shl rcx, 0x3c
    rcx = t65;

    // 0x181090ce8: or rax, rcx
    rax = t66;

    // 0x181090cf5: mov r8, rax
    r8 = v6586;

    // 0x181090cf8: xor r8, rdi
    r8 = t67;

    // 0x181090cfb: imul r8, rdi
    r8 = t68;

    // 0x181090cff: mov rcx, r8
    rcx = v6604;

    // 0x181090d02: shr rcx, 0x3c
    rcx = t69;

    // 0x181090d06: mov rsi, r8
    rsi = v6604;

    // 0x181090d09: shr rsi, 0x20
    rsi = t70;

    // 0x181090d0d: shr rsi, cl
    rsi = t71;

    // 0x181090d10: xor rsi, r8
    rsi = t72;

    // 0x181090d1d: mov r11, rax
    r11 = v6586;

    // 0x181090d20: xor r11, r9
    r11 = t73;

    // 0x181090d23: imul r11, r9
    r11 = t74;

    // 0x181090d27: mov rcx, r11
    rcx = v6651;

    // 0x181090d2a: shr rcx, 0x3c
    rcx = t75;

    // 0x181090d2e: mov r8, r11
    r8 = v6651;

    // 0x181090d31: shr r8, 0x20
    r8 = t76;

    // 0x181090d35: shr r8, cl
    r8 = t77;

    // 0x181090d38: imul rsi, rdi
    rsi = t78;

    // 0x181090d3c: xor r8, r11
    r8 = t79;

    // 0x181090d3f: imul r8, r9
    r8 = t80;

    // 0x181090d43: xor r8, rsi
    r8 = t81;

    // 0x181090d50: mov r9, rax
    r9 = v6586;

    // 0x181090d53: xor r9, rdi
    r9 = t82;

    // 0x181090d56: imul r9, rdi
    r9 = t83;

    // 0x181090d5a: mov rcx, r9
    rcx = v6713;

    // 0x181090d5d: shr rcx, 0x3c
    rcx = t84;

    // 0x181090d61: mov r11, r9
    r11 = v6713;

    // 0x181090d64: shr r11, 0x20
    r11 = t85;

    // 0x181090d68: shr r11, cl
    r11 = t86;

    // 0x181090d75: xor rcx, r8
    rcx = t87;

    // 0x181090d78: xor r11, r9
    r11 = t88;

    // 0x181090d7b: imul r11, rdi
    r11 = t89;

    // 0x181090d7f: xor r11, rsi
    r11 = t90;

    // 0x181090d8c: xor rdi, r11
    rdi = t91;

    // 0x181090d8f: or rdi, rcx
    rdi = t92;

    // 0x181090d9c: xor rax, r8
    rax = t93;

    // 0x181090d9f: imul rax, r8
    rax = t94;

    // 0x181090da3: mov rcx, rax
    rcx = v6794;

    // 0x181090da6: shr rcx, 0x3c
    rcx = t95;

    // 0x181090daa: mov r9, rax
    r9 = v6794;

    // 0x181090dad: shr r9, 0x20
    r9 = t96;

    // 0x181090db1: shr r9, cl
    r9 = t97;

    // 0x181090db4: xor r9, rax
    r9 = t98;

    // 0x181090db7: imul r9, r8
    r9 = t99;

    // 0x181090dbb: xor r9, rsi
    r9 = t100;

    // 0x181090dc8: xor rax, r9
    rax = t101;

    // 0x181090dcb: mov ecx, edx
    rcx = t102;

    // 0x181090dcd: and cl, 8
    rcx = t103;

    // 0x181090dd0: shr cl, 3
    rcx = t104;

    // 0x181090dd3: shr r10, 0x3f
    r10 = t105;

    // 0x181090dd7: mov edx, r12d
    rdx = t106;

    // 0x181090dda: and dl, 8
    rdx = t107;

    // 0x181090ddd: shr dl, 3
    rdx = t108;

    // 0x181090de0: xor r10b, dl
    r10 = t109;

    // 0x181090de3: mov ebx, edx
    rbx = t110;

    // 0x181090de5: xor bl, cl
    rbx = t111;

    // 0x181090de7: and bl, r10b
    rbx = t112;

    // 0x181090dea: xor bl, cl
    rbx = t113;

    // 0x181090dec: or rax, rdi
    rax = t114;

    // 0x181090def: not bl
    rbx = t115;

    // 0x181090df1: setne al
    rax = t116;

    // 0x181090df4: and al, bl
    rax = t117;

    // 0x181090dfd: movzx r14d, dl
    r14 = t118;

    // 0x181090e05: mov rax, qword ptr [rbp - 0xf0]
    rax = v5321;

    // 0x181090e13: add rax, qword ptr [rbp - 0x100]
    rax = v6974;

    // 0x181090e21: add rax, qword ptr [rbp - 0xe0]
    rax = v6990;

    // 0x181090e28: add rax, qword ptr [rbp - 0xc8]
    rax = v6998;

    // 0x181090e2f: mov rdx, rax
    rdx = v7006;

    // 0x181090e3f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5972;

    // 0x181090e4a: add rax, rdx
    rax = v7018;

    // 0x181090e5f: mov r11, qword ptr [rbp - 0x118]
    r11 = v4278;

    // 0x181090e66: imul rdx, r11
    rdx = t119;

    // 0x181090e6a: mov r12, qword ptr [rbp - 0x38]
    r12 = v5032;

    // 0x181090e6e: mov rax, r12
    rax = v7061;

    // 0x181090e75: mov r9, qword ptr [rbp - 0x30]
    r9 = v5529;

    // 0x181090e79: or rax, r9
    rax = v7065;

    // 0x181090e7e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3802;

    // 0x181090e8d: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4045;

    // 0x181090ea9: mov r8, qword ptr [rbp - 0x18]
    r8 = v5304;

    // 0x181090eb1: setne bl
    rbx = t120;

    // 0x181090eb4: mov r8, qword ptr [rbp - 0x120]
    r8 = v4156;

    // 0x181090ed4: imul rax, r11
    rax = v7055;

    // 0x181090ee6: imul rdi, rax
    rdi = t121;

    // 0x181090eea: add rdi, rdx
    rdi = t122;

    // 0x181090eed: imul r11, r10
    r11 = t123;

    // 0x181090ef1: imul rax, rcx
    rax = t124;

    // 0x181090ef5: add rax, r11
    rax = t125;

    // 0x181090f14: add rdx, rax
    rdx = v7203;

    // 0x181090f17: add rcx, rax
    rcx = v7203;

    // 0x181090f1a: mov r15, qword ptr [rbp - 0x80]
    r15 = v5929;

    // 0x181090f22: sub rcx, rdx
    rcx = v7231;

    // 0x181090f25: add rdx, rdi
    rdx = v7187;

    // 0x181090f2c: add rdx, rcx
    rdx = v7253;

    // 0x181090f3d: mov r11, qword ptr [rbp - 0x140]
    r11 = v4291;

    // 0x181090f44: imul rcx, r11
    rcx = t126;

    // 0x181090f48: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4176;

    // 0x181090f5a: mov rax, rdi
    rax = v7285;

    // 0x181090f61: add rax, rcx
    rax = v7279;

    // 0x181090f68: imul rcx, r11
    rcx = t127;

    // 0x181090f6c: add rcx, qword ptr [rbp - 0x148]
    rcx = t128;

    // 0x181090f77: imul r11, r10
    r11 = t129;

    // 0x181090f7b: add rcx, rdi
    rcx = v7311;

    // 0x181090f7e: add r11, rdi
    r11 = v7323;

    // 0x181090f81: mov rsi, rcx
    rsi = v7327;

    // 0x181090f84: imul rsi, r12
    rsi = v7343;

    // 0x181090f88: add rax, rsi
    rax = t130;

    // 0x181090f8b: sub r11, rsi
    r11 = t131;

    // 0x181090f8e: sub rcx, rsi
    rcx = t132;

    // 0x181090f91: mov rsi, r11
    rsi = v7357;

    // 0x181090f94: mov r12, qword ptr [rbp - 0x40]
    r12 = v5351;

    // 0x181090f98: imul rsi, r12
    rsi = v7373;

    // 0x181090f9c: add rax, rsi
    rax = t133;

    // 0x181090f9f: sub rcx, rsi
    rcx = t134;

    // 0x181090fa2: sub r11, rsi
    r11 = t135;

    // 0x181090fa9: add rax, rcx
    rax = v7381;

    // 0x181090fac: sub r11, rcx
    r11 = v7397;

    // 0x181090faf: mov rcx, r14
    rcx = v6965;

    // 0x181090fb2: or rcx, r15
    rcx = v7239;

    // 0x181090fb9: mov r10, r15
    r10 = v7239;

    // 0x181090fc0: mov r15, r11
    r15 = v7447;

    // 0x181090fc3: mov r9, qword ptr [rbp - 0x68]
    r9 = v2846;

    // 0x181090fd0: mov r8, qword ptr [rbp - 0x88]
    r8 = v4750;

    // 0x181090fd7: mov rsi, r8
    rsi = v7472;

    // 0x181090fdd: add r15, rax
    r15 = v7409;

    // 0x181090fe0: mov rax, qword ptr [rbp - 0x158]
    rax = v4304;

    // 0x181090fe7: mov r11, rax
    r11 = v7491;

    // 0x181090fea: sub r11, rsi
    r11 = v7493;

    // 0x181091005: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5467;

    // 0x181091013: mov r13, qword ptr [rbp - 0x150]
    r13 = v3561;

    // 0x18109101a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7032;

    // 0x18109102a: setne dl
    rdx = t136;

    // 0x181091037: imul rbx, rax
    rbx = t137;

    // 0x18109103b: or dl, dil
    rdx = t136;

    // 0x181091049: imul r11, rcx
    r11 = v7495;

    // 0x18109104d: sub rbx, rsi
    rbx = v7582;

    // 0x181091050: sub rbx, r11
    rbx = t138;

    // 0x181091053: mov rdi, r14
    rdi = v6965;

    // 0x18109105a: add rbx, r11
    rbx = v7616;

    // 0x18109105d: add rbx, rsi
    rbx = v7642;

    // 0x181091064: mov rax, qword ptr [rbp - 0x98]
    rax = v4317;

    // 0x18109106b: mov rdx, rax
    rdx = v7669;

    // 0x18109106e: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4447;

    // 0x181091075: sub rdx, rsi
    rdx = t139;

    // 0x181091078: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v7675;

    // 0x181091080: add rdx, rsi
    rdx = t140;

    // 0x18109108d: imul rsi, rdx
    rsi = t141;

    // 0x1810910ae: sub rsi, rax
    rsi = t142;

    // 0x1810910b1: mov r9, qword ptr [rbp - 0x70]
    r9 = v4176;

    // 0x1810910b9: sub rdx, rax
    rdx = t143;

    // 0x1810910c6: imul r8, rax
    r8 = t144;

    // 0x1810910d4: imul r11, rax
    r11 = t145;

    // 0x1810910d8: lea rbx, [rsi + rax]
    rbx = v7669;

    // 0x1810910dc: sub rdx, rsi
    rdx = v7741;

    // 0x1810910df: mov r14, rdx
    r14 = v7763;

    // 0x1810910e2: mov r15, qword ptr [rbp - 0x38]
    r15 = v5032;

    // 0x1810910e6: imul r14, r15
    r14 = v7771;

    // 0x1810910ea: add rsi, r14
    rsi = v7775;

    // 0x1810910ed: sub r8, rsi
    r8 = t146;

    // 0x1810910f0: sub r11, rsi
    r11 = t147;

    // 0x1810910f3: neg rsi
    rsi = t148;

    // 0x1810910f6: imul rsi, r12
    rsi = v7803;

    // 0x1810910fa: add r14, rsi
    r14 = t149;

    // 0x1810910fd: add rbx, r14
    rbx = t150;

    // 0x181091100: sub rdx, r14
    rdx = t151;

    // 0x181091103: sub r8, rsi
    r8 = t152;

    // 0x181091106: mov rax, r8
    rax = v7839;

    // 0x181091109: sub r11, rsi
    r11 = t153;

    // 0x18109110c: mov r8, qword ptr [rbp - 0x30]
    r8 = v5529;

    // 0x181091114: add rbx, rdx
    rbx = v7823;

    // 0x181091117: sub rax, rdx
    rax = v7847;

    // 0x18109111a: sub r11, rdx
    r11 = v7849;

    // 0x181091121: add rbx, rax
    rbx = v7863;

    // 0x181091124: sub r11, rax
    r11 = v7879;

    // 0x18109112b: add r11, rbx
    r11 = v7891;

    // 0x181091143: mov rax, qword ptr [rbp - 0x168]
    rax = v4330;

    // 0x18109114e: mov rsi, r15
    rsi = v7773;

    // 0x181091151: mov r10, r15
    r10 = v7773;

    // 0x181091154: or rsi, r8
    rsi = v7940;

    // 0x181091157: or rsi, r9
    rsi = v7944;

    // 0x18109115d: mov r8, r12
    r8 = v7375;

    // 0x181091160: mov rbx, rsi
    rbx = v7958;

    // 0x181091175: add r14, r11
    r14 = v7936;

    // 0x18109118a: add rbx, r11
    rbx = v7989;

    // 0x18109118d: mov r9, qword ptr [rbp - 0x58]
    r9 = v7427;

    // 0x181091195: add rbx, r14
    rbx = v7979;

    // 0x1810911a9: mov r11, qword ptr [rbp - 0x170]
    r11 = v4343;

    // 0x1810911b0: imul rdx, r11
    rdx = t154;

    // 0x1810911b8: add rdx, r11
    rdx = v8032;

    // 0x1810911c2: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4356;

    // 0x1810911c9: mov r15, qword ptr [rbp - 0x90]
    r15 = v2844;

    // 0x1810911d0: sub rdx, r15
    rdx = v8061;

    // 0x1810911d3: imul rdx, rcx
    rdx = v8065;

    // 0x1810911d7: mov rbx, rdx
    rbx = v8073;

    // 0x1810911da: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6415;

    // 0x1810911e1: shl rcx, 0x1e
    rcx = t155;

    // 0x1810911e5: mov rax, qword ptr [rbp - 0x50]
    rax = v6275;

    // 0x1810911e9: or rax, rcx
    rax = t156;

    // 0x1810911ec: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6531;

    // 0x1810911f3: add dl, byte ptr [rbp - 0x10]
    rdx = t157;

    // 0x181091200: and rcx, rax
    rcx = t158;

    // 0x181091203: movzx edx, dl
    rdx = t159;

    // 0x181091206: shl rdx, 0x3c
    rdx = t160;

    // 0x18109120a: or rcx, rdx
    rcx = t161;

    // 0x181091217: imul r11, rcx
    r11 = t162;

    // 0x18109121b: sub r11, r15
    r11 = v8136;

    // 0x18109121e: sub r11, rbx
    r11 = t163;

    // 0x181091225: add r11, rbx
    r11 = v8077;

    // 0x181091228: add r11, r15
    r11 = v8160;

    // 0x181091235: mov rbx, r15
    rbx = v8063;

    // 0x181091238: xor rbx, rdx
    rbx = v8176;

    // 0x18109123f: mov rcx, rbx
    rcx = v8187;

    // 0x181091246: mov r14, rbx
    r14 = v8187;

    // 0x181091267: mov rbx, r15
    rbx = v8063;

    // 0x18109126a: xor rbx, r11
    rbx = v8238;

    // 0x181091271: mov rcx, rbx
    rcx = v8249;

    // 0x181091278: mov r14, rbx
    r14 = v8249;

    // 0x18109128c: mov rdx, r15
    rdx = v8063;

    // 0x18109128f: mov r14, qword ptr [rbp - 0x180]
    r14 = v4369;

    // 0x181091296: sub rdx, r14
    rdx = t164;

    // 0x181091299: mov rcx, r10
    rcx = v7942;

    // 0x18109129c: imul rcx, rdx
    rcx = v8300;

    // 0x1810912a8: lea rbx, [rcx + r14]
    rbx = t165;

    // 0x1810912ac: and r14, 0xffffffffffffff00
    r14 = t166;

    // 0x1810912b3: mov r12, r14
    r12 = v8331;

    // 0x1810912ba: or r14, r12
    r14 = t167;

    // 0x1810912c7: imul r11, r14
    r11 = t168;

    // 0x1810912cb: sub r11, rbx
    r11 = t169;

    // 0x1810912ce: mov r14, r8
    r14 = v7965;

    // 0x1810912d1: imul r11, r8
    r11 = v8355;

    // 0x1810912d5: add rcx, r11
    rcx = t170;

    // 0x1810912d8: add r11, rbx
    r11 = t171;

    // 0x1810912db: sub rdx, rcx
    rdx = t172;

    // 0x1810912de: mov r8, qword ptr [rbp - 0x30]
    r8 = v5529;

    // 0x1810912e6: add rcx, rdx
    rcx = v8369;

    // 0x1810912e9: add r11, rdx
    r11 = v8377;

    // 0x1810912ec: neg rcx
    rcx = t173;

    // 0x1810912f3: add r11, rcx
    r11 = v8407;

    // 0x181091307: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4382;

    // 0x18109130e: imul rcx, rdx
    rcx = t174;

    // 0x181091316: add rcx, rdx
    rcx = v8448;

    // 0x181091319: mov rbx, qword ptr [rbp - 0x190]
    rbx = v4408;

    // 0x181091331: mov r11, qword ptr [rbp - 0x198]
    r11 = v4395;

    // 0x181091366: mov r9, qword ptr [rbp - 0x80]
    r9 = v5929;

    // 0x18109136a: or rax, r9
    rax = v8549;

    // 0x18109136d: mov r12, rdi
    r12 = v7636;

    // 0x181091370: or rax, rdi
    rax = v8553;

    // 0x18109137a: or rdx, r11
    rdx = v8569;

    // 0x18109137d: add rax, qword ptr [rbp - 0xb8]
    rax = v3421;

    // 0x1810913a0: mov rax, r15
    rax = v8063;

    // 0x1810913a3: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v4434;

    // 0x1810913ad: imul rax, qword ptr [rbp - 0xa0]
    rax = v8638;

    // 0x1810913bf: mov rcx, rdi
    rcx = v8636;

    // 0x1810913c2: mov rbx, rdi
    rbx = v8636;

    // 0x1810913fe: add rdi, rdx
    rdi = v8664;

    // 0x181091401: add rcx, rdx
    rcx = v8664;

    // 0x181091404: add r10, rdx
    r10 = v8664;

    // 0x181091407: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7150;

    // 0x18109140b: mov r15, qword ptr [rbp - 0x38]
    r15 = v5032;

    // 0x18109140f: or rdx, r15
    rdx = v8716;

    // 0x181091416: sub rdi, rdx
    rdi = v8692;

    // 0x18109141d: sub rcx, rdx
    rcx = v8700;

    // 0x181091420: sub r10, rdx
    r10 = v8708;

    // 0x181091423: add rdx, rdi
    rdx = v8739;

    // 0x181091426: sub rcx, rdi
    rcx = v8743;

    // 0x181091429: sub r10, rdi
    r10 = v8751;

    // 0x18109143d: sub r11, rdx
    r11 = v8690;

    // 0x181091440: add rdi, rdx
    rdi = v8759;

    // 0x181091447: mov rbx, r8
    rbx = v8393;

    // 0x18109144a: sub rcx, r11
    rcx = v8767;

    // 0x18109144d: sub r10, r11
    r10 = v8775;

    // 0x181091450: add rdi, r11
    rdi = v8813;

    // 0x181091453: mov r11, r9
    r11 = v8551;

    // 0x18109145a: sub r10, rcx
    r10 = v8827;

    // 0x18109145d: add rdi, rcx
    rdi = v8845;

    // 0x181091464: add rdi, r10
    rdi = v8865;

    // 0x18109147c: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v4421;

    // 0x181091495: mov rax, rsi
    rax = v8898;

    // 0x18109149c: add rax, rdx
    rax = v8894;

    // 0x1810914b5: add rcx, rsi
    rcx = v8918;

    // 0x1810914b8: add r8, rsi
    r8 = v8918;

    // 0x1810914bf: add rax, rcx
    rax = v8948;

    // 0x1810914c2: sub r8, rcx
    r8 = v8940;

    // 0x1810914c9: add r8, rax
    r8 = v8952;

    // 0x1810914dd: mov r8, qword ptr [rbp - 0x70]
    r8 = v4176;

    // 0x1810914ef: add rax, rcx
    rax = v8999;

    // 0x1810914f2: imul rax, r14
    rax = v9001;

    // 0x18109150a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4265;

    // 0x181091514: sub rcx, rdx
    rcx = v9037;

    // 0x181091532: add rax, rcx
    rax = v9009;

    // 0x181091535: add rax, rdx
    rax = v9069;

    // 0x181091549: add rcx, rsi
    rcx = v9087;

    // 0x18109156b: add rcx, rax
    rcx = v9124;

    // 0x18109156e: imul rcx, r14
    rcx = v9126;

    // 0x181091590: add rcx, rax
    rcx = v9134;

    // 0x1810915a4: add rax, rdx
    rax = v9172;

    // 0x1810915b8: mov rdx, rdi
    rdx = v9035;

    // 0x1810915c2: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v4955;

    // 0x1810915c9: sub rdi, rax
    rdi = v9219;

    // 0x1810915d9: imul rcx, r14
    rcx = v9231;

    // 0x1810915dd: add rcx, rax
    rcx = v9239;

    // 0x1810915f0: mov rdi, rdx
    rdi = v9205;

    // 0x181091604: add rdx, rax
    rdx = v9273;

    // 0x18109160e: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4925;

    // 0x18109162a: add rax, rcx
    rax = v9312;

    // 0x181091653: lea rax, [rdi + rcx]
    rax = v9353;

    // 0x181091657: imul rax, r15
    rax = v9355;

    // 0x18109166b: imul rdx, r14
    rdx = v9371;

    // 0x181091679: sub rdi, rcx
    rdi = v9383;

    // 0x18109167c: mov rsi, rdi
    rsi = v9403;

    // 0x181091683: sub rdi, rsi
    rdi = v9403;

    // 0x181091686: mov r8, rdi
    r8 = v9417;

    // 0x1810916a4: add rax, rcx
    rax = v9449;

    // 0x1810916a7: add rax, rsi
    rax = v9457;

    // 0x1810916aa: add rax, rdi
    rax = v9465;

    // 0x1810916be: mov r12, r13
    r12 = v7541;

    // 0x1810916c8: pop rbp
    rbp = v2057;

    // 0x1807fd914: mov rbp, rsp
    rbp = v9514;

    // 0x1807fd91e: mov rax, qword ptr [r12]
    rax = v7543;

    // 0x1807fd929: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1807fd931: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v9285;

    // 0x1807fd94d: mov rcx, rsi
    rcx = v9562;

    // 0x1807fd953: mov rdx, rcx
    rdx = v9566;

    // 0x1807fd98e: mov rbx, r10
    rbx = v9630;

    // 0x1807fd9ac: or r15, r9
    r15 = v9611;

    // 0x1807fd9af: mov r14, r9
    r14 = v9611;

    // 0x1807fd9b9: add rdi, r8
    rdi = v9677;

    // 0x1807fd9dd: mov r8d, dword ptr [r12 + 8]
    r8 = t175;

    // 0x1807fd9e9: mov r8, qword ptr [r12 + 0x38]
    r8 = v7483;

    // 0x1807fd9f2: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1807fd9fe: mov r8, qword ptr [r12 + 0x78]
    r8 = v7650;

    // 0x1807fda07: mov r8, qword ptr [r12 + 0x80]
    r8 = v7911;

    // 0x1807fda16: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1807fda25: mov r8, qword ptr [r12 + 0xb8]
    r8 = v8042;

    // 0x1807fda31: mov r8, qword ptr [r12 + 0xc8]
    r8 = v8168;

    // 0x1807fda40: mov rax, qword ptr [r12 + 0xf0]
    rax = v8427;

    // 0x1807fda5b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v8458;

    // 0x1807fda6a: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1807fda79: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8869;

    // 0x1807fda88: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1807fdab5: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v9184;

    // 0x1807fdac4: mov r8, qword ptr [r12 + 0x198]
    r8 = v9099;

    // 0x1807fdaeb: mov r12, r11
    r12 = v9551;

    // 0x1807fdb20: mov r11, r9
    r11 = v10029;

    // 0x1807fdb23: add rdi, rax
    rdi = t176;

    // 0x1807fdb26: sub rsi, rdi
    rsi = t177;

    // 0x1807fdb33: add r8, rsi
    r8 = t178;

    // 0x1807fdb43: mov r9, r10
    r9 = v9750;

    // 0x1807fdb46: sub r9, rdi
    r9 = t179;

    // 0x1807fdb49: add r9, rsi
    r9 = t180;

    // 0x1807fdb4c: mov rsi, r11
    rsi = v10031;

    // 0x1807fdb4f: mov rax, r11
    rax = v10031;

    // 0x1807fdb59: imul rsi, r8
    rsi = v10051;

    // 0x1807fdb5d: sub r9, rsi
    r9 = t181;

    // 0x1807fdb6a: add r10, r9
    r10 = t182;

    // 0x1807fdb6d: sub r8, rsi
    r8 = t183;

    // 0x1807fdb70: add rsi, rdi
    rsi = t184;

    // 0x1807fdb77: imul r10, rbx
    r10 = v10115;

    // 0x1807fdb7b: sub r8, r10
    r8 = t185;

    // 0x1807fdb7e: add rsi, r10
    rsi = t186;

    // 0x1807fdb8c: add rsi, r8
    rsi = v10162;

    // 0x1807fdbae: mov r8, rcx
    r8 = v9566;

    // 0x1807fdbc1: mov r8, rsi
    r8 = v10229;

    // 0x1807fdbc4: imul r8, rax
    r8 = v10237;

    // 0x1807fdbf1: imul r10, rbx
    r10 = v10270;

    // 0x1807fdbff: add r11, rsi
    r11 = v10314;

    // 0x1807fdc26: mov rdi, rax
    rdi = v10365;

    // 0x1807fdc35: mov r10, rdx
    r10 = v10392;

    // 0x1807fdc49: mov r9, qword ptr [rbp - 0x90]
    r9 = v9880;

    // 0x1807fdc50: mov r8, r9
    r8 = v10414;

    // 0x1807fdc53: xor r8, rax
    r8 = v10412;

    // 0x1807fdc5a: mov rcx, r8
    rcx = v10425;

    // 0x1807fdc61: mov rdx, r8
    rdx = v10425;

    // 0x1807fdc6b: add rdi, rsi
    rdi = v10373;

    // 0x1807fdc83: mov rsi, r9
    rsi = v10414;

    // 0x1807fdc86: mov rdi, r9
    rdi = v10414;

    // 0x1807fdc89: xor rsi, rax
    rsi = v10484;

    // 0x1807fdc90: mov rcx, rsi
    rcx = v10497;

    // 0x1807fdc97: mov r8, rsi
    r8 = v10497;

    // 0x1807fdca4: mov rbx, r8
    rbx = v10526;

    // 0x1807fdcb1: xor r9, r8
    r9 = v10535;

    // 0x1807fdcb8: mov rcx, r9
    rcx = v10544;

    // 0x1807fdcbf: mov rsi, r9
    rsi = v10544;

    // 0x1807fdce1: mov r8, rdi
    r8 = v10488;

    // 0x1807fdce4: xor r8, rax
    r8 = v10595;

    // 0x1807fdceb: mov rcx, r8
    rcx = v10606;

    // 0x1807fdcf2: mov r9, r8
    r9 = v10606;

    // 0x1807fdd20: mov rax, qword ptr [rbp - 0xa8]
    rax = v9854;

    // 0x1807fdd27: sub r10, rax
    r10 = t187;

    // 0x1807fdd2a: imul r10, qword ptr [rbp - 0x58]
    r10 = v10673;

    // 0x1807fdd2f: add r10, rax
    r10 = t188;

    // 0x1807fdd66: mov r9, rdi
    r9 = v10488;

    // 0x1807fdd69: xor r9, r8
    r9 = v10758;

    // 0x1807fdd70: mov rcx, r9
    rcx = v10769;

    // 0x1807fdd77: mov rbx, r9
    rbx = v10769;

    // 0x1807fdd9d: mov rbx, rdx
    rbx = v10833;

    // 0x1807fddaa: mov r9, rdi
    r9 = v10488;

    // 0x1807fddad: xor r9, rdx
    r9 = v10837;

    // 0x1807fddb4: mov rcx, r9
    rcx = v10848;

    // 0x1807fddbb: mov r8, r9
    r8 = v10848;

    // 0x1807fdddf: mov r9, rdi
    r9 = v10488;

    // 0x1807fdde2: xor r9, rsi
    r9 = v10906;

    // 0x1807fdde9: mov rcx, r9
    rcx = v10917;

    // 0x1807fddf0: mov rdx, r9
    rdx = v10917;

    // 0x1807fde15: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10031;

    // 0x1807fde30: sub rsi, rax
    rsi = v11007;

    // 0x1807fde33: imul rsi, rcx
    rsi = v11009;

    // 0x1807fde59: mov r9, rdi
    r9 = v10488;

    // 0x1807fde5c: xor r9, r8
    r9 = v11054;

    // 0x1807fde63: mov rcx, r9
    rcx = v11065;

    // 0x1807fde6a: mov r14, r9
    r14 = v11065;

    // 0x1807fdea6: mov r9, rdi
    r9 = v10488;

    // 0x1807fdea9: mov r13, rdi
    r13 = v10488;

    // 0x1807fdeac: xor r9, r8
    r9 = v11147;

    // 0x1807fdeb3: mov rcx, r9
    rcx = v11160;

    // 0x1807fdeba: mov r14, r9
    r14 = v11160;

    // 0x1807fdeee: mov rdi, rcx
    rdi = v11237;

    // 0x1807fdeff: mov r9, r13
    r9 = v11151;

    // 0x1807fdf02: xor r9, r8
    r9 = v11257;

    // 0x1807fdf09: mov rcx, r9
    rcx = v11268;

    // 0x1807fdf10: mov rbx, r9
    rbx = v11268;

    // 0x1807fdf2b: add rsi, rax
    rsi = v11017;

    // 0x1807fdf2e: mov rax, rbx
    rax = v11308;

    // 0x1807fdf4f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10195;

    // 0x1807fdf53: mov r9, rdi
    r9 = v11360;

    // 0x1807fdf56: xor r9, rax
    r9 = v11358;

    // 0x1807fdf5d: mov rcx, r9
    rcx = v11371;

    // 0x1807fdf64: mov rdx, r9
    rdx = v11371;

    // 0x1807fdf6e: add r12, rsi
    r12 = v11326;

    // 0x1807fdf82: mov r9, rdi
    r9 = v11360;

    // 0x1807fdf85: mov r8, rdi
    r8 = v11360;

    // 0x1807fdf88: xor r9, rsi
    r9 = v11419;

    // 0x1807fdf8f: mov rcx, r9
    rcx = v11432;

    // 0x1807fdf96: mov rax, r9
    rax = v11432;

    // 0x1807fdfa7: mov r15, qword ptr [rbp - 0x58]
    r15 = v9632;

    // 0x1807fdfae: mov r13, qword ptr [rbp - 0x48]
    r13 = v9973;

    // 0x1807fdfc9: imul r9, rcx
    r9 = v11487;

    // 0x1807fdfe9: mov rdi, rcx
    rdi = v11546;

    // 0x1807fdffd: mov rsi, r8
    rsi = v11423;

    // 0x1807fe000: xor rsi, rdx
    rsi = v11561;

    // 0x1807fe007: mov rcx, rsi
    rcx = v11572;

    // 0x1807fe00e: mov rbx, rsi
    rbx = v11572;

    // 0x1807fe046: mov rsi, r8
    rsi = v11423;

    // 0x1807fe049: xor rsi, rbx
    rsi = v11645;

    // 0x1807fe050: mov rcx, rsi
    rcx = v11656;

    // 0x1807fe057: mov r14, rsi
    r14 = v11656;

    // 0x1807fe0a9: mov rsi, r8
    rsi = v11423;

    // 0x1807fe0ac: xor rsi, rdx
    rsi = v11770;

    // 0x1807fe0b3: mov rcx, rsi
    rcx = v11781;

    // 0x1807fe0ba: mov r10, rsi
    r10 = v11781;

    // 0x1807fe0eb: mov r11, qword ptr [rbp - 0x18]
    r11 = v9841;

    // 0x1807fe0ef: mov rsi, r11
    rsi = v11856;

    // 0x1807fe0f9: mov rcx, rsi
    rcx = v11867;

    // 0x1807fe100: mov rax, rsi
    rax = v11867;

    // 0x1807fe117: mov r14, r11
    r14 = v11856;

    // 0x1807fe121: mov rcx, r14
    rcx = v11914;

    // 0x1807fe128: mov rsi, r14
    rsi = v11914;

    // 0x1807fe14a: mov r10, r11
    r10 = v11856;

    // 0x1807fe154: mov rcx, r10
    rcx = v11976;

    // 0x1807fe15b: mov r14, r10
    r14 = v11976;

    // 0x1807fe19a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9671;

    // 0x1807fe1a4: lea rdx, [r9 + r8]
    rdx = v11508;

    // 0x1807fe1d3: mov r14, r11
    r14 = v11856;

    // 0x1807fe1dd: mov rcx, r14
    rcx = v12133;

    // 0x1807fe1e4: mov r13, r14
    r13 = v12133;

    // 0x1807fe21f: mov rcx, r11
    rcx = v12215;

    // 0x1807fe226: mov r14, r11
    r14 = v12215;

    // 0x1807fe23a: mov r15, qword ptr [rbp - 0x40]
    r15 = v10454;

    // 0x1807fe256: sub r14, r8
    r14 = v12280;

    // 0x1807fe259: sub r14, rsi
    r14 = v12288;

    // 0x1807fe275: add rdx, rsi
    rdx = v12323;

    // 0x1807fe28d: add rcx, rax
    rcx = v12341;

    // 0x1807fe294: mov r8, qword ptr [rbp - 0x98]
    r8 = v9828;

    // 0x1807fe29b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9737;

    // 0x1807fe29f: sub rsi, r8
    rsi = t189;

    // 0x1807fe2a2: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10877;

    // 0x1807fe2a9: or r12, qword ptr [rbp - 0xb0]
    r12 = v10989;

    // 0x1807fe2b0: or r12, qword ptr [rbp - 0x60]
    r12 = v12397;

    // 0x1807fe2b4: mov rax, r12
    rax = v12404;

    // 0x1807fe2be: imul rax, rsi
    rax = v12387;

    // 0x1807fe2c2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9789;

    // 0x1807fe2c9: sub rcx, r8
    rcx = t190;

    // 0x1807fe2cc: sub rcx, rax
    rcx = t191;

    // 0x1807fe2cf: mov rdx, rsi
    rdx = v12387;

    // 0x1807fe2d5: add rax, r8
    rax = t192;

    // 0x1807fe2d8: imul rcx, qword ptr [rbp - 0x50]
    rcx = v12438;

    // 0x1807fe2dd: add rax, rcx
    rax = t193;

    // 0x1807fe2e0: sub rdx, rcx
    rdx = t194;

    // 0x1807fe2e3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12096;

    // 0x1807fe2e7: or rcx, rdi
    rcx = v12316;

    // 0x1807fe2ee: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12043;

    // 0x1807fe2f2: or rsi, rcx
    rsi = v12486;

    // 0x1807fe2fd: add rdx, rax
    rdx = v12468;

    // 0x1807fe304: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10195;

    // 0x1807fe30a: mov r10, qword ptr [rbp - 0x30]
    r10 = v9802;

    // 0x1807fe30e: or eax, r10d
    rax = t195;

    // 0x1807fe311: lea r11d, [rsi + r10]
    r11 = t196;

    // 0x1807fe315: mov ecx, r11d
    rcx = t196;

    // 0x1807fe31b: mov rax, qword ptr [rbp - 0x10]
    rax = v9763;

    // 0x1807fe31f: sub rax, rsi
    rax = v12574;

    // 0x1807fe326: imul r12, rax
    r12 = v12576;

    // 0x1807fe332: mov rax, rsi
    rax = v12547;

    // 0x1807fe338: and ecx, r8d
    rcx = t197;

    // 0x1807fe33e: mov rbx, r10
    rbx = v12551;

    // 0x1807fe341: shr rbx, 0x18
    rbx = t198;

    // 0x1807fe345: mov r9, rsi
    r9 = v12547;

    // 0x1807fe352: lea r14d, [r9 + rbx]
    r14 = t199;

    // 0x1807fe356: or r9d, ebx
    r9 = t200;

    // 0x1807fe35d: seta dil
    rdi = t201;

    // 0x1807fe367: seta r15b
    r15 = t202;

    // 0x1807fe36b: add r14d, edi
    r14 = t203;

    // 0x1807fe36e: mov edx, r14d
    rdx = t203;

    // 0x1807fe371: and edx, r8d
    rdx = t204;

    // 0x1807fe374: sub r14d, r9d
    r14 = t205;

    // 0x1807fe377: sub r14d, r15d
    r14 = t206;

    // 0x1807fe37a: and r8d, r14d
    r8 = t207;

    // 0x1807fe37d: shl r14, 0x18
    r14 = t208;

    // 0x1807fe381: or r11, r14
    r11 = v12744;

    // 0x1807fe384: lea r14, [r12 + rax]
    r14 = v12595;

    // 0x1807fe38c: shr r10, 0x30
    r10 = t209;

    // 0x1807fe393: or r13d, r10d
    r13 = t210;

    // 0x1807fe39a: seta cl
    rcx = t211;

    // 0x1807fe39d: add ebx, edi
    rbx = t212;

    // 0x1807fe3a7: sete sil
    rsi = t213;

    // 0x1807fe3ab: and esi, edi
    rsi = t214;

    // 0x1807fe3ad: or esi, ecx
    rsi = t215;

    // 0x1807fe3b4: seta dil
    rdi = t216;

    // 0x1807fe3b8: add r9d, r15d
    r9 = t217;

    // 0x1807fe3bb: neg r9d
    r9 = t218;

    // 0x1807fe3c7: sete cl
    rcx = t219;

    // 0x1807fe3ca: and ecx, r15d
    rcx = t220;

    // 0x1807fe3cd: or ecx, edi
    rcx = t221;

    // 0x1807fe3cf: add ecx, r13d
    rcx = t222;

    // 0x1807fe3d2: add eax, r10d
    rax = t223;

    // 0x1807fe3d5: add eax, esi
    rax = t224;

    // 0x1807fe3d7: sub eax, ecx
    rax = t225;

    // 0x1807fe3e3: and r9, r11
    r9 = t226;

    // 0x1807fe3e6: shl rax, 0x30
    rax = t227;

    // 0x1807fe3ea: or r9, rax
    r9 = t228;

    // 0x1807fe3ed: mov r15, qword ptr [rbp - 0x10]
    r15 = v12576;

    // 0x1807fe3ff: mov r8, rdi
    r8 = v12991;

    // 0x1807fe402: mov rbx, qword ptr [rbp - 0x128]
    rbx = v9651;

    // 0x1807fe409: or r8, rbx
    r8 = v13000;

    // 0x1807fe40c: mov r11, qword ptr [rbp - 0x20]
    r11 = v12486;

    // 0x1807fe410: mov rcx, r11
    rcx = v13009;

    // 0x1807fe413: or rcx, r8
    rcx = v13002;

    // 0x1807fe416: or rcx, qword ptr [rbp - 0x28]
    rcx = v12043;

    // 0x1807fe41a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9802;

    // 0x1807fe41e: sub rdx, r9
    rdx = t229;

    // 0x1807fe425: add rdx, r9
    rdx = v12961;

    // 0x1807fe42c: sub r9, r14
    r9 = t230;

    // 0x1807fe42f: mov r12, qword ptr [rbp - 0x50]
    r12 = v11495;

    // 0x1807fe433: imul r9, r12
    r9 = v13060;

    // 0x1807fe437: add r14, r9
    r14 = t231;

    // 0x1807fe43a: sub r15, r9
    r15 = t232;

    // 0x1807fe43d: mov rax, qword ptr [rbp - 0x38]
    rax = v12506;

    // 0x1807fe445: add r15, r14
    r15 = v13074;

    // 0x1807fe448: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9893;

    // 0x1807fe44f: mov r10, qword ptr [rbp - 0x130]
    r10 = v9776;

    // 0x1807fe456: sub r10, r9
    r10 = t233;

    // 0x1807fe459: mov r13, qword ptr [rbp - 0xe0]
    r13 = v12404;

    // 0x1807fe460: mov rcx, r13
    rcx = v13116;

    // 0x1807fe463: imul rcx, r10
    rcx = v13108;

    // 0x1807fe475: sub rdx, r9
    rdx = t234;

    // 0x1807fe478: sub rdx, rcx
    rdx = t235;

    // 0x1807fe485: add rsi, rdx
    rsi = t236;

    // 0x1807fe488: sub r10, rcx
    r10 = t237;

    // 0x1807fe48b: add rcx, r9
    rcx = t238;

    // 0x1807fe48e: imul rsi, r12
    rsi = v13151;

    // 0x1807fe492: mov r14, r12
    r14 = v13068;

    // 0x1807fe495: add rcx, rsi
    rcx = t239;

    // 0x1807fe498: sub r10, rsi
    r10 = t240;

    // 0x1807fe49f: add r10, rcx
    r10 = v13181;

    // 0x1807fe4a2: mov rsi, r10
    rsi = v13201;

    // 0x1807fe4a5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9945;

    // 0x1807fe4ac: mov rcx, r10
    rcx = v13211;

    // 0x1807fe4af: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9789;

    // 0x1807fe4b6: sub rcx, rdx
    rcx = t241;

    // 0x1807fe4bd: add rcx, rdx
    rcx = v13215;

    // 0x1807fe4c0: mov r12, qword ptr [rbp - 0x140]
    r12 = v9815;

    // 0x1807fe4c7: mov rdx, qword ptr [rbp - 0x138]
    rdx = v9867;

    // 0x1807fe4ce: sub r12, rdx
    r12 = t242;

    // 0x1807fe4d1: mov r9, r13
    r9 = v13116;

    // 0x1807fe4d4: imul r9, r12
    r9 = v13241;

    // 0x1807fe4d8: mov r13, qword ptr [rbp - 0x148]
    r13 = v9724;

    // 0x1807fe4df: sub r13, rdx
    r13 = t243;

    // 0x1807fe4e2: add rdx, r9
    rdx = t244;

    // 0x1807fe4e5: sub r13, r9
    r13 = t245;

    // 0x1807fe4e8: sub r12, r9
    r12 = t246;

    // 0x1807fe4eb: imul r13, r14
    r13 = v13273;

    // 0x1807fe4ef: add rdx, r13
    rdx = t247;

    // 0x1807fe4f2: sub r12, r13
    r12 = t248;

    // 0x1807fe4f9: add r12, rdx
    r12 = v13293;

    // 0x1807fe4fc: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11741;

    // 0x1807fe511: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12364;

    // 0x1807fe515: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9499;

    // 0x1807fe51f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12528;

    // 0x1807fe539: mov rax, qword ptr [rbp - 0x30]
    rax = v13041;

    // 0x1807fe54b: setne cl
    rcx = t249;

    // 0x1807fe54e: mov rdx, rbx
    rdx = v13000;

    // 0x1807fe559: or r8, r11
    r8 = v13009;

    // 0x1807fe574: add rdx, rcx
    rdx = v13455;

    // 0x1807fe577: imul rdx, qword ptr [rbp - 0x98]
    rdx = t250;

    // 0x1807fe586: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9854;

    // 0x1807fe58d: mov r15, qword ptr [rbp - 0xc0]
    r15 = v9893;

    // 0x1807fe594: imul r15d, ecx
    r15 = t251;

    // 0x1807fe598: sub rcx, r15
    rcx = t252;

    // 0x1807fe59b: mov rax, qword ptr [rbp - 0x150]
    rax = v9999;

    // 0x1807fe5a2: or rdi, rax
    rdi = v13497;

    // 0x1807fe5a5: or rdi, r14
    rdi = v13179;

    // 0x1807fe5a8: or rdi, qword ptr [rbp - 0x60]
    rdi = v13506;

    // 0x1807fe5ac: or rdi, r11
    rdi = v13513;

    // 0x1807fe5af: mov r8, qword ptr [rbp - 0x28]
    r8 = v12043;

    // 0x1807fe5b3: or rdi, r8
    rdi = v13520;

    // 0x1807fe5b6: imul rdi, rcx
    rdi = v13489;

    // 0x1807fe5ba: add rdi, r15
    rdi = t253;

    // 0x1807fe5c4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9880;

    // 0x1807fe5cb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10392;

    // 0x1807fe5d2: sub rsi, rdx
    rsi = v13561;

    // 0x1807fe5e7: sub rcx, rsi
    rcx = v13577;

    // 0x1807fe5ee: add rcx, rsi
    rcx = v13571;

    // 0x1807fe5f1: add rdx, rcx
    rdx = v13593;

    // 0x1807fe5fb: add rcx, rdx
    rcx = v13601;

    // 0x1807fe608: mov r12, qword ptr [rbp - 0x158]
    r12 = v9919;

    // 0x1807fe615: or r8, rdx
    r8 = v13640;

    // 0x1807fe61b: mov r10, qword ptr [rbp - 0x160]
    r10 = v9906;

    // 0x1807fe622: mov rdi, r10
    rdi = v13657;

    // 0x1807fe635: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9632;

    // 0x1807fe63d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9973;

    // 0x1807fe643: mov r11, qword ptr [rbp - 0x88]
    r11 = v9671;

    // 0x1807fe651: mov rsi, qword ptr [rbp - 0x108]
    rsi = v11546;

    // 0x1807fe65a: mov rdx, rax
    rdx = v13497;

    // 0x1807fe666: or rax, rcx
    rax = v13702;

    // 0x1807fe669: or rax, r11
    rax = v13747;

    // 0x1807fe66c: or rax, qword ptr [rbp - 0x40]
    rax = v13754;

    // 0x1807fe67c: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10031;

    // 0x1807fe692: or rax, rcx
    rax = v13761;

    // 0x1807fe695: or rax, rsi
    rax = v13803;

    // 0x1807fe698: imul rdi, rax
    rdi = v13661;

    // 0x1807fe69c: mul r12
    rax = v13649;

    // 0x1807fe69f: add rdx, rdi
    rdx = v13817;

    // 0x1807fe6c0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9536;

    // 0x1807fe6de: sub r15d, eax
    r15 = t254;

    // 0x1807fe6e1: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10989;

    // 0x1807fe6e8: imul r15d, r8d
    r15 = t254;

    // 0x1807fe6ec: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9945;

    // 0x1807fe6f7: sub ecx, r15d
    rcx = t255;

    // 0x1807fe6fd: add ecx, r15d
    rcx = t254;

    // 0x1807fe700: add ecx, eax
    rcx = t256;

    // 0x1807fe709: mov r10, qword ptr [rbp - 0x168]
    r10 = v9750;

    // 0x1807fe736: mov rdx, rdi
    rdx = v14045;

    // 0x1807fe749: mov rdx, qword ptr [rbp - 0x170]
    rdx = v9932;

    // 0x1807fe750: mov rax, rdx
    rax = v14081;

    // 0x1807fe791: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10877;

    // 0x1807fe7b4: add rcx, rdx
    rcx = v14169;

    // 0x1807fe7b7: imul rcx, r8
    rcx = v14171;

    // 0x1807fe7d0: mov r8, qword ptr [rbp - 0x28]
    r8 = v12043;

    // 0x1807fe7d4: or r8, qword ptr [rbp - 0x50]
    r8 = v11495;

    // 0x1807fe7d8: sub rdx, rsi
    rdx = v14183;

    // 0x1807fe7e8: imul rdi, r8
    rdi = v14224;

    // 0x1807fe801: add rax, r10
    rax = v13981;

    // 0x1807fe807: add rax, rsi
    rax = v14266;

    // 0x1807fe80d: add rax, r8
    rax = v14282;

    // 0x1807fe821: mov r12, r9
    r12 = v13339;

    // 0x1807fe82b: pop rbp
    rbp = v9509;

    // 0x1803b20ef: mov rsp, r12
    rsp = v14316;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7265;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13352;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13096;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13209;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8011;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13229;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13398;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13313;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13465;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13540;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13621;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8972;

    // 0x1801ddadf: mov r15, r8
    r15 = v14350;

    // 0x1801ddae2: mov r14, rdx
    r14 = v14360;

    // 0x1801ddae5: mov rax, rcx
    rax = v14358;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t257;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v10685;

    // 0x1801ddb01: imul r8, rdx
    r8 = t258;

    // 0x1801ddb05: mov rdi, r8
    rdi = v14538;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t259;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v14538;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t260;

    // 0x1801ddb13: shr rdi, cl
    rdi = t261;

    // 0x1801ddb16: xor rdi, r8
    rdi = t262;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t263;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t264;

    // 0x1801ddb20: shl rsi, 0x3a
    rsi = t265;

    // 0x1801ddb24: or rsi, rax
    rsi = t266;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t267;

    // 0x1801ddb42: imul rax, rdi
    rax = t268;

    // 0x1801ddb50: xor rcx, r15
    rcx = t269;

    // 0x1801ddb53: xor rcx, rax
    rcx = t270;

    // 0x1801ddb60: imul rax, rdi
    rax = t271;

    // 0x1801ddb6b: sub r8, rax
    r8 = t272;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v14613;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t280;
    *(uint8_t*)0x7fff001fee7e = t281;
    *(uint8_t*)0x7fff001fee7d = t282;
    *(uint8_t*)0x7fff001fee7c = t283;
    *(uint8_t*)0x7fff001fee7b = t284;
    *(uint8_t*)0x7fff001fee7a = t285;
    *(uint8_t*)0x7fff001fee79 = t286;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t294;
    *(uint8_t*)0x7fff001feebe = t295;
    *(uint8_t*)0x7fff001feebd = t296;
    *(uint8_t*)0x7fff001feebc = t297;
    *(uint8_t*)0x7fff001feebb = t298;
    *(uint8_t*)0x7fff001feeba = t299;
    *(uint8_t*)0x7fff001feeb9 = t300;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t301;
    *(uint8_t*)0x7fff001feec6 = t302;
    *(uint8_t*)0x7fff001feec5 = t303;
    *(uint8_t*)0x7fff001feec4 = t304;
    *(uint8_t*)0x7fff001feec3 = t305;
    *(uint8_t*)0x7fff001feec2 = t306;
    *(uint8_t*)0x7fff001feec1 = t307;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t308;
    *(uint8_t*)0x7fff001feee6 = t309;
    *(uint8_t*)0x7fff001feee5 = t310;
    *(uint8_t*)0x7fff001feee4 = t311;
    *(uint8_t*)0x7fff001feee3 = t312;
    *(uint8_t*)0x7fff001feee2 = t313;
    *(uint8_t*)0x7fff001feee1 = t314;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t315;
    *(uint8_t*)0x7fff001feefe = t316;
    *(uint8_t*)0x7fff001feefd = t317;
    *(uint8_t*)0x7fff001feefc = t318;
    *(uint8_t*)0x7fff001feefb = t319;
    *(uint8_t*)0x7fff001feefa = t320;
    *(uint8_t*)0x7fff001feef9 = t321;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t322;
    *(uint8_t*)0x7fff001fef0e = t323;
    *(uint8_t*)0x7fff001fef0d = t324;
    *(uint8_t*)0x7fff001fef0c = t325;
    *(uint8_t*)0x7fff001fef0b = t326;
    *(uint8_t*)0x7fff001fef0a = t327;
    *(uint8_t*)0x7fff001fef09 = t328;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t329;
    *(uint8_t*)0x7fff001fef36 = t330;
    *(uint8_t*)0x7fff001fef35 = t331;
    *(uint8_t*)0x7fff001fef34 = t332;
    *(uint8_t*)0x7fff001fef33 = t333;
    *(uint8_t*)0x7fff001fef32 = t334;
    *(uint8_t*)0x7fff001fef31 = t335;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t343;
    *(uint8_t*)0x7fff001fef7e = t344;
    *(uint8_t*)0x7fff001fef7d = t345;
    *(uint8_t*)0x7fff001fef7c = t346;
    *(uint8_t*)0x7fff001fef7b = t347;
    *(uint8_t*)0x7fff001fef7a = t348;
    *(uint8_t*)0x7fff001fef79 = t349;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t350;
    *(uint8_t*)0x7fff001fefbe = t351;
    *(uint8_t*)0x7fff001fefbd = t352;
    *(uint8_t*)0x7fff001fefbc = t353;
    *(uint8_t*)0x7fff001fefbb = t354;
    *(uint8_t*)0x7fff001fefba = t355;
    *(uint8_t*)0x7fff001fefb9 = t356;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c6271: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021bbe2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021bbf0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18021bc02: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18021bc14: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18021bc29: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x181090118: push rbp
    *(uint8_t*)0x7fff001fee37 = t350;
    *(uint8_t*)0x7fff001fee36 = t351;
    *(uint8_t*)0x7fff001fee35 = t352;
    *(uint8_t*)0x7fff001fee34 = t353;
    *(uint8_t*)0x7fff001fee33 = t354;
    *(uint8_t*)0x7fff001fee32 = t355;
    *(uint8_t*)0x7fff001fee31 = t356;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18109012b: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x18109013f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2846;

    // 0x18109014f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4d05a9a6dbe45394;

    // 0x181090155: mov dword ptr [rbp - 0x44], ecx
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x181090162: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4d05a9a6dbe45393;

    // 0x181090179: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd2b15c6d56b68a66;

    // 0x181090182: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2918;

    // 0x1810901c2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2984;

    // 0x181090216: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18109021c: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18109022f: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x18109025b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3082;

    // 0x181090269: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810902b2: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810902c6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3290;

    // 0x1810902f5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3367;

    // 0x18109030e: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x71;
    *(uint8_t*)0x7fff001fec6e = 0xa4;
    *(uint8_t*)0x7fff001fec6d = 0xe0;
    *(uint8_t*)0x7fff001fec6c = 0xa6;
    *(uint8_t*)0x7fff001fec6b = 0xe4;
    *(uint8_t*)0x7fff001fec6a = 0x5d;
    *(uint8_t*)0x7fff001fec69 = 0x13;
    *(uint64_t*)0x7fff001fec68 = v3394;

    // 0x181090324: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3421;

    // 0x18109032f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3440;

    // 0x181090421: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3715;

    // 0x181090467: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3802;

    // 0x1810904d2: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3929;

    // 0x181090515: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4007;

    // 0x181090533: mov qword ptr [rbp - 0x128], r14
    *(uint64_t*)0x7fff001fed08 = v4045;

    // 0x181090593: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v4156;

    // 0x1810905a0: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4176;

    // 0x1810905a7: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4111;

    // 0x1810905ae: mov qword ptr [rbp - 0x150], r13
    *(uint64_t*)0x7fff001fece0 = v3561;

    // 0x1810905bc: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t357;
    *(uint8_t*)0x7fff001fecee = t358;
    *(uint8_t*)0x7fff001feced = t359;
    *(uint8_t*)0x7fff001fecec = t360;
    *(uint8_t*)0x7fff001feceb = t361;
    *(uint8_t*)0x7fff001fecea = t362;
    *(uint8_t*)0x7fff001fece9 = t363;
    *(uint64_t*)0x7fff001fece8 = v4218;

    // 0x1810905dc: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x7f;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xb6;
    *(uint64_t*)0x7fff001fec60 = v4244;

    // 0x1810905ea: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4265;

    // 0x1810905f5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t364;
    *(uint8_t*)0x7fff001fed1e = t365;
    *(uint8_t*)0x7fff001fed1d = t366;
    *(uint8_t*)0x7fff001fed1c = t367;
    *(uint8_t*)0x7fff001fed1b = t368;
    *(uint8_t*)0x7fff001fed1a = t369;
    *(uint8_t*)0x7fff001fed19 = t370;
    *(uint64_t*)0x7fff001fed18 = v4278;

    // 0x181090600: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t371;
    *(uint8_t*)0x7fff001fecf6 = t372;
    *(uint8_t*)0x7fff001fecf5 = t373;
    *(uint8_t*)0x7fff001fecf4 = t374;
    *(uint8_t*)0x7fff001fecf3 = t375;
    *(uint8_t*)0x7fff001fecf2 = t376;
    *(uint8_t*)0x7fff001fecf1 = t377;
    *(uint64_t*)0x7fff001fecf0 = v4291;

    // 0x18109060b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t378;
    *(uint8_t*)0x7fff001fecde = t379;
    *(uint8_t*)0x7fff001fecdd = t380;
    *(uint8_t*)0x7fff001fecdc = t381;
    *(uint8_t*)0x7fff001fecdb = t382;
    *(uint8_t*)0x7fff001fecda = t383;
    *(uint8_t*)0x7fff001fecd9 = t384;
    *(uint64_t*)0x7fff001fecd8 = v4304;

    // 0x181090619: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t385;
    *(uint8_t*)0x7fff001fed9e = t386;
    *(uint8_t*)0x7fff001fed9d = t387;
    *(uint8_t*)0x7fff001fed9c = t388;
    *(uint8_t*)0x7fff001fed9b = t389;
    *(uint8_t*)0x7fff001fed9a = t390;
    *(uint8_t*)0x7fff001fed99 = t391;
    *(uint64_t*)0x7fff001fed98 = v4317;

    // 0x181090627: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v4330;

    // 0x181090635: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t392;
    *(uint8_t*)0x7fff001fecc6 = t393;
    *(uint8_t*)0x7fff001fecc5 = t394;
    *(uint8_t*)0x7fff001fecc4 = t395;
    *(uint8_t*)0x7fff001fecc3 = t396;
    *(uint8_t*)0x7fff001fecc2 = t397;
    *(uint8_t*)0x7fff001fecc1 = t398;
    *(uint64_t*)0x7fff001fecc0 = v4343;

    // 0x181090643: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t399;
    *(uint8_t*)0x7fff001fecbe = t400;
    *(uint8_t*)0x7fff001fecbd = t401;
    *(uint8_t*)0x7fff001fecbc = t402;
    *(uint8_t*)0x7fff001fecbb = t403;
    *(uint8_t*)0x7fff001fecba = t404;
    *(uint8_t*)0x7fff001fecb9 = t405;
    *(uint64_t*)0x7fff001fecb8 = v4356;

    // 0x181090651: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t406;
    *(uint8_t*)0x7fff001fecb6 = t407;
    *(uint8_t*)0x7fff001fecb5 = t408;
    *(uint8_t*)0x7fff001fecb4 = t409;
    *(uint8_t*)0x7fff001fecb3 = t410;
    *(uint8_t*)0x7fff001fecb2 = t411;
    *(uint8_t*)0x7fff001fecb1 = t412;
    *(uint64_t*)0x7fff001fecb0 = v4369;

    // 0x18109065f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t413;
    *(uint8_t*)0x7fff001fecae = t414;
    *(uint8_t*)0x7fff001fecad = t415;
    *(uint8_t*)0x7fff001fecac = t416;
    *(uint8_t*)0x7fff001fecab = t417;
    *(uint8_t*)0x7fff001fecaa = t418;
    *(uint8_t*)0x7fff001feca9 = t419;
    *(uint64_t*)0x7fff001feca8 = v4382;

    // 0x18109066d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4395;

    // 0x18109067b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4408;

    // 0x181090689: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4421;

    // 0x181090697: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x30;
    *(uint8_t*)0x7fff001fec96 = 0x65;
    *(uint8_t*)0x7fff001fec95 = 0xa7;
    *(uint8_t*)0x7fff001fec94 = 0x15;
    *(uint8_t*)0x7fff001fec93 = 0x38;
    *(uint8_t*)0x7fff001fec92 = 0xa3;
    *(uint8_t*)0x7fff001fec91 = 0x13;
    *(uint64_t*)0x7fff001fec90 = v4434;

    // 0x1810906a5: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v4447;

    // 0x181090773: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4702;

    // 0x18109077e: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4725;

    // 0x181090792: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4750;

    // 0x1810907c9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4804;

    // 0x181090835: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xa1;
    *(uint8_t*)0x7fff001fec7e = 0xe9;
    *(uint8_t*)0x7fff001fec7d = 0x34;
    *(uint8_t*)0x7fff001fec7c = 0xd8;
    *(uint8_t*)0x7fff001fec7b = 0xa6;
    *(uint8_t*)0x7fff001fec7a = 0x67;
    *(uint8_t*)0x7fff001fec79 = 0xbf;
    *(uint64_t*)0x7fff001fec78 = v4925;

    // 0x18109084a: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x18;
    *(uint8_t*)0x7fff001fec8e = 0x6;
    *(uint8_t*)0x7fff001fec8d = 0x9c;
    *(uint8_t*)0x7fff001fec8c = 0x67;
    *(uint8_t*)0x7fff001fec8b = 0x6c;
    *(uint8_t*)0x7fff001fec8a = 0x7c;
    *(uint8_t*)0x7fff001fec89 = 0xb9;
    *(uint64_t*)0x7fff001fec88 = v4955;

    // 0x181090865: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v4977;

    // 0x181090877: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5011;

    // 0x18109088b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5032;

    // 0x18109096e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5304;

    // 0x181090980: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v5321;

    // 0x181090997: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5351;

    // 0x1810909a2: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5373;

    // 0x1810909ed: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v5467;

    // 0x181090a22: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5529;

    // 0x181090b2d: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v5858;

    // 0x181090b42: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v5884;

    // 0x181090b5f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5929;

    // 0x181090b67: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5947;

    // 0x181090b7e: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5972;

    // 0x181090ba2: lea edi, [r12 + 0x3f]
    *(bytes<0>*)<sym> = t420;

    // 0x181090bae: and ebx, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x181090bb2: cmp ebx, 0x3f
    *(bytes<0>*)<sym> = t422;

    // 0x181090bb8: lea r13d, [rax + r10]
    *(bytes<0>*)<sym> = t423;

    // 0x181090bbf: and esi, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x181090bc4: mov r8d, eax
    *(bytes<0>*)<sym> = t425;

    // 0x181090bca: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t426;
    *(uint8_t*)0x7fff001fed76 = t427;
    *(uint8_t*)0x7fff001fed75 = t428;
    *(uint8_t*)0x7fff001fed74 = t429;
    *(uint64_t*)0x7fff001fed70 = v6058;

    // 0x181090bd1: lea r11d, [r12 + rcx]
    *(bytes<0>*)<sym> = t430;

    // 0x181090bd8: and r8d, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x181090bdd: cmp ebx, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x181090beb: movups xmmword ptr [rbx + r9], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x181090bf0: lea r9d, [rdx + r13]
    *(bytes<0>*)<sym> = t433;

    // 0x181090bf4: dec r9d
    *(bytes<0>*)<sym> = t434;

    // 0x181090bfa: add r14d, edx
    *(bytes<0>*)<sym> = t435;

    // 0x181090bfd: and r9d, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x181090c00: cmp esi, r9d
    *(bytes<0>*)<sym> = t437;

    // 0x181090c07: mov ebx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x181090c0c: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint64_t*)0x7fff001fee20 = v6172;

    // 0x181090c13: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t443;

    // 0x181090c1e: add r10d, r13d
    *(bytes<0>*)<sym> = t444;

    // 0x181090c24: neg esi
    *(bytes<0>*)<sym> = t445;

    // 0x181090c26: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t446;

    // 0x181090c33: mov r15d, r13d
    *(bytes<0>*)<sym> = t447;

    // 0x181090c3c: or edi, 0x3fffffc0
    *(bytes<0>*)<sym> = t448;

    // 0x181090c42: sub r11d, edi
    *(bytes<0>*)<sym> = t449;

    // 0x181090c45: not edi
    *(bytes<0>*)<sym> = t450;

    // 0x181090c47: and r11d, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x181090c4f: and edi, esi
    *(bytes<0>*)<sym> = t452;

    // 0x181090c53: cmp r11d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x181090c56: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t454;
    *(uint8_t*)0x7fff001fede6 = t455;
    *(uint8_t*)0x7fff001fede5 = t456;
    *(uint8_t*)0x7fff001fede4 = t457;
    *(uint8_t*)0x7fff001fede3 = t458;
    *(uint8_t*)0x7fff001fede2 = t459;
    *(uint8_t*)0x7fff001fede1 = t460;
    *(uint64_t*)0x7fff001fede0 = v6275;

    // 0x181090c5e: mov ebx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x181090c60: sub ebx, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x181090c63: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t463;

    // 0x181090c6c: add eax, edx
    *(bytes<0>*)<sym> = t464;

    // 0x181090c6e: sub eax, r13d
    *(bytes<0>*)<sym> = t465;

    // 0x181090c71: add eax, esi
    *(bytes<0>*)<sym> = t466;

    // 0x181090c73: mov edx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x181090c79: cmp r11d, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x181090c7f: sub eax, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x181090c83: and esi, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x181090c85: sub r14d, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x181090c88: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t471;
    *(uint8_t*)0x7fff001fed3e = t472;
    *(uint8_t*)0x7fff001fed3d = t473;
    *(uint8_t*)0x7fff001fed3c = t474;
    *(uint8_t*)0x7fff001fed3b = t475;
    *(uint8_t*)0x7fff001fed3a = t476;
    *(uint8_t*)0x7fff001fed39 = t477;
    *(uint64_t*)0x7fff001fed38 = v6415;

    // 0x181090c8f: and ecx, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x181090c92: cmp ecx, esi
    *(bytes<0>*)<sym> = t479;

    // 0x181090c9b: cmp ecx, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x181090ca9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint64_t*)0x7fff001fee20 = v6478;

    // 0x181090cd2: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t481;
    *(uint8_t*)0x7fff001fed4e = t482;
    *(uint8_t*)0x7fff001fed4d = t483;
    *(uint8_t*)0x7fff001fed4c = t484;
    *(uint8_t*)0x7fff001fed4b = t485;
    *(uint8_t*)0x7fff001fed4a = t486;
    *(uint8_t*)0x7fff001fed49 = t487;
    *(uint64_t*)0x7fff001fed48 = v6531;

    // 0x181090cd9: add edx, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x181090ce1: movzx ecx, dl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x181090dcb: mov ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x181090dd7: mov edx, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x181090de3: mov ebx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x181090dfd: movzx r14d, dl
    *(bytes<0>*)<sym> = t494;

    // 0x181090e4d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7032;

    // 0x181090ecd: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7150;

    // 0x181090fb5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7427;

    // 0x181090ffb: mov dword ptr [rbp - 0x60], r13d
    *(uint32_t*)0x7fff001fedd0 = 0x44;

    // 0x18109101e: mov qword ptr [r13], rbx
    *(uint64_t*)0x7fff001fee40 = v7543;

    // 0x181091022: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v7265;

    // 0x181091026: mov qword ptr [r13 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t502;
    *(uint8_t*)0x7fff001fee7e = t503;
    *(uint8_t*)0x7fff001fee7d = t504;
    *(uint8_t*)0x7fff001fee7c = t505;
    *(uint8_t*)0x7fff001fee7b = t506;
    *(uint8_t*)0x7fff001fee7a = t507;
    *(uint8_t*)0x7fff001fee79 = t508;
    *(uint64_t*)0x7fff001fee78 = v7483;

    // 0x181091041: mov dword ptr [rbp - 0x1c], eax
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x181091060: mov qword ptr [r13 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t509;
    *(uint8_t*)0x7fff001feebe = t510;
    *(uint8_t*)0x7fff001feebd = t511;
    *(uint8_t*)0x7fff001feebc = t512;
    *(uint8_t*)0x7fff001feebb = t513;
    *(uint8_t*)0x7fff001feeba = t514;
    *(uint8_t*)0x7fff001feeb9 = t515;
    *(uint64_t*)0x7fff001feeb8 = v7650;

    // 0x18109112e: mov qword ptr [r13 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t516;
    *(uint8_t*)0x7fff001feec6 = t517;
    *(uint8_t*)0x7fff001feec5 = t518;
    *(uint8_t*)0x7fff001feec4 = t519;
    *(uint8_t*)0x7fff001feec3 = t520;
    *(uint8_t*)0x7fff001feec2 = t521;
    *(uint8_t*)0x7fff001feec1 = t522;
    *(uint64_t*)0x7fff001feec0 = v7911;

    // 0x181091198: mov qword ptr [r13 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8011;

    // 0x1810911bb: mov qword ptr [r13 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t523;
    *(uint8_t*)0x7fff001feefe = t524;
    *(uint8_t*)0x7fff001feefd = t525;
    *(uint8_t*)0x7fff001feefc = t526;
    *(uint8_t*)0x7fff001feefb = t527;
    *(uint8_t*)0x7fff001feefa = t528;
    *(uint8_t*)0x7fff001feef9 = t529;
    *(uint64_t*)0x7fff001feef8 = v8042;

    // 0x181091203: movzx edx, dl
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x181091250: mov qword ptr [r13 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t532;
    *(uint8_t*)0x7fff001fef0e = t533;
    *(uint8_t*)0x7fff001fef0d = t534;
    *(uint8_t*)0x7fff001fef0c = t535;
    *(uint8_t*)0x7fff001fef0b = t536;
    *(uint8_t*)0x7fff001fef0a = t537;
    *(uint8_t*)0x7fff001fef09 = t538;
    *(uint64_t*)0x7fff001fef08 = v8168;

    // 0x1810912f6: mov qword ptr [r13 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t539;
    *(uint8_t*)0x7fff001fef36 = t540;
    *(uint8_t*)0x7fff001fef35 = t541;
    *(uint8_t*)0x7fff001fef34 = t542;
    *(uint8_t*)0x7fff001fef33 = t543;
    *(uint8_t*)0x7fff001fef32 = t544;
    *(uint8_t*)0x7fff001fef31 = t545;
    *(uint64_t*)0x7fff001fef30 = v8427;

    // 0x18109138b: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t546;
    *(uint8_t*)0x7fff001fef66 = t547;
    *(uint8_t*)0x7fff001fef65 = t548;
    *(uint8_t*)0x7fff001fef64 = t549;
    *(uint8_t*)0x7fff001fef63 = t550;
    *(uint8_t*)0x7fff001fef62 = t551;
    *(uint8_t*)0x7fff001fef61 = t552;
    *(uint64_t*)0x7fff001fef60 = v8458;

    // 0x181091392: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8585;

    // 0x181091399: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8593;

    // 0x181091467: mov qword ptr [r13 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v8869;

    // 0x1810914cc: mov qword ptr [r13 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v8972;

    // 0x18109154c: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9099;

    // 0x1810915a7: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9184;

    // 0x181091607: mov qword ptr [r13 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9285;

    // 0x18109162d: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v9320;

    // 0x1807fd913: push rbp
    *(uint8_t*)0x7fff001fee37 = t553;
    *(uint8_t*)0x7fff001fee36 = t554;
    *(uint8_t*)0x7fff001fee35 = t555;
    *(uint8_t*)0x7fff001fee34 = t556;
    *(uint8_t*)0x7fff001fee33 = t557;
    *(uint8_t*)0x7fff001fee32 = t558;
    *(uint8_t*)0x7fff001fee31 = t559;
    *(uint64_t*)0x7fff001fee30 = v9509;

    // 0x1807fd922: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x88;
    *(uint8_t*)0x7fff001fed5e = 0x54;
    *(uint8_t*)0x7fff001fed5d = 0xdb;
    *(uint8_t*)0x7fff001fed5c = 0xf2;
    *(uint8_t*)0x7fff001fed5b = 0x59;
    *(uint8_t*)0x7fff001fed5a = 0x35;
    *(uint8_t*)0x7fff001fed59 = 0xe1;
    *(uint64_t*)0x7fff001fed58 = v9536;

    // 0x1807fd973: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf0cf9dd2a01a874a;

    // 0x1807fd987: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x240bd219dccf8d9a;

    // 0x1807fd99e: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x240bd219dccf8d99;

    // 0x1807fd9a5: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9651;

    // 0x1807fd9d6: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v9499;

    // 0x1807fd9dd: mov r8d, dword ptr [r12 + 8]
    *(bytes<0>*)<sym> = t560;

    // 0x1807fd9e2: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t561;
    *(uint8_t*)0x7fff001fecee = t562;
    *(uint8_t*)0x7fff001feced = t563;
    *(uint8_t*)0x7fff001fecec = t564;
    *(uint8_t*)0x7fff001feceb = t499;
    *(uint8_t*)0x7fff001fecea = t500;
    *(uint8_t*)0x7fff001fece9 = t501;
    *(uint64_t*)0x7fff001fece8 = v9724;

    // 0x1807fd9ee: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t565;
    *(uint8_t*)0x7fff001fedce = t566;
    *(uint8_t*)0x7fff001fedcd = t567;
    *(uint8_t*)0x7fff001fedcc = t568;
    *(uint8_t*)0x7fff001fedcb = t569;
    *(uint8_t*)0x7fff001fedca = t570;
    *(uint8_t*)0x7fff001fedc9 = t571;
    *(uint64_t*)0x7fff001fedc8 = v9737;

    // 0x1807fd9f7: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v9750;

    // 0x1807fda03: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t572;
    *(uint8_t*)0x7fff001fee26 = t573;
    *(uint8_t*)0x7fff001fee25 = t574;
    *(uint8_t*)0x7fff001fee24 = t575;
    *(uint8_t*)0x7fff001fee23 = t576;
    *(uint8_t*)0x7fff001fee22 = t577;
    *(uint8_t*)0x7fff001fee21 = t578;
    *(uint64_t*)0x7fff001fee20 = v9763;

    // 0x1807fda0f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t579;
    *(uint8_t*)0x7fff001fed06 = t580;
    *(uint8_t*)0x7fff001fed05 = t581;
    *(uint8_t*)0x7fff001fed04 = t582;
    *(uint8_t*)0x7fff001fed03 = t583;
    *(uint8_t*)0x7fff001fed02 = t584;
    *(uint8_t*)0x7fff001fed01 = t585;
    *(uint64_t*)0x7fff001fed00 = v9776;

    // 0x1807fda1e: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t586;
    *(uint8_t*)0x7fff001fed66 = t587;
    *(uint8_t*)0x7fff001fed65 = t588;
    *(uint8_t*)0x7fff001fed64 = t589;
    *(uint8_t*)0x7fff001fed63 = t590;
    *(uint8_t*)0x7fff001fed62 = t591;
    *(uint8_t*)0x7fff001fed61 = t592;
    *(uint64_t*)0x7fff001fed60 = v9789;

    // 0x1807fda2d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t593;
    *(uint8_t*)0x7fff001fee06 = t594;
    *(uint8_t*)0x7fff001fee05 = t595;
    *(uint8_t*)0x7fff001fee04 = t596;
    *(uint8_t*)0x7fff001fee03 = t597;
    *(uint8_t*)0x7fff001fee02 = t598;
    *(uint8_t*)0x7fff001fee01 = t599;
    *(uint64_t*)0x7fff001fee00 = v9802;

    // 0x1807fda39: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t600;
    *(uint8_t*)0x7fff001fecf6 = t601;
    *(uint8_t*)0x7fff001fecf5 = t602;
    *(uint8_t*)0x7fff001fecf4 = t603;
    *(uint8_t*)0x7fff001fecf3 = t604;
    *(uint8_t*)0x7fff001fecf2 = t605;
    *(uint8_t*)0x7fff001fecf1 = t606;
    *(uint64_t*)0x7fff001fecf0 = v9815;

    // 0x1807fda48: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t607;
    *(uint8_t*)0x7fff001fed9e = t608;
    *(uint8_t*)0x7fff001fed9d = t609;
    *(uint8_t*)0x7fff001fed9c = t610;
    *(uint8_t*)0x7fff001fed9b = t611;
    *(uint8_t*)0x7fff001fed9a = t612;
    *(uint8_t*)0x7fff001fed99 = t613;
    *(uint64_t*)0x7fff001fed98 = v9828;

    // 0x1807fda57: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v9841;

    // 0x1807fda63: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t614;
    *(uint8_t*)0x7fff001fed8e = t615;
    *(uint8_t*)0x7fff001fed8d = t616;
    *(uint8_t*)0x7fff001fed8c = t617;
    *(uint8_t*)0x7fff001fed8b = t618;
    *(uint8_t*)0x7fff001fed8a = t619;
    *(uint8_t*)0x7fff001fed89 = t620;
    *(uint64_t*)0x7fff001fed88 = v9854;

    // 0x1807fda72: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t621;
    *(uint8_t*)0x7fff001fecfe = t622;
    *(uint8_t*)0x7fff001fecfd = t623;
    *(uint8_t*)0x7fff001fecfc = t624;
    *(uint8_t*)0x7fff001fecfb = t625;
    *(uint8_t*)0x7fff001fecfa = t626;
    *(uint8_t*)0x7fff001fecf9 = t627;
    *(uint64_t*)0x7fff001fecf8 = v9867;

    // 0x1807fda81: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9880;

    // 0x1807fda90: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t628;
    *(uint8_t*)0x7fff001fed76 = t629;
    *(uint8_t*)0x7fff001fed75 = t630;
    *(uint8_t*)0x7fff001fed74 = t631;
    *(uint8_t*)0x7fff001fed73 = t632;
    *(uint8_t*)0x7fff001fed72 = t633;
    *(uint8_t*)0x7fff001fed71 = t634;
    *(uint64_t*)0x7fff001fed70 = v9893;

    // 0x1807fda9f: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9906;

    // 0x1807fdaae: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9919;

    // 0x1807fdabd: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x70;
    *(uint8_t*)0x7fff001fecc6 = 0x4f;
    *(uint8_t*)0x7fff001fecc5 = 0x29;
    *(uint8_t*)0x7fff001fecc4 = 0x32;
    *(uint8_t*)0x7fff001fecc3 = 0x7;
    *(uint8_t*)0x7fff001fecc2 = 0x1a;
    *(uint8_t*)0x7fff001fecc1 = 0xa0;
    *(uint64_t*)0x7fff001fecc0 = v9932;

    // 0x1807fdacc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x41;
    *(uint8_t*)0x7fff001fed6e = 0xbd;
    *(uint8_t*)0x7fff001fed6d = 0x98;
    *(uint8_t*)0x7fff001fed6c = 0xc6;
    *(uint8_t*)0x7fff001fed6b = 0x6c;
    *(uint8_t*)0x7fff001fed6a = 0x44;
    *(uint8_t*)0x7fff001fed69 = 0x8;
    *(uint64_t*)0x7fff001fed68 = v9945;

    // 0x1807fdadd: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v9704;

    // 0x1807fdafe: cmp r11, r8
    *(bytes<0>*)<sym> = 0x36f29b06453ee6f9;

    // 0x1807fdb05: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9999;

    // 0x1807fdb19: cmp r11, r8
    *(bytes<0>*)<sym> = 0x36f29b06453ee6fa;

    // 0x1807fdb52: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10031;

    // 0x1807fdb73: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9632;

    // 0x1807fdb81: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9671;

    // 0x1807fdb9d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10195;

    // 0x1807fdc38: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10392;

    // 0x1807fdc6e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v10454;

    // 0x1807fdd3f: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xac;
    *(uint8_t*)0x7fff001fed16 = 0xe9;
    *(uint8_t*)0x7fff001fed15 = 0x16;
    *(uint8_t*)0x7fff001fed14 = 0x1e;
    *(uint8_t*)0x7fff001fed13 = 0x89;
    *(uint8_t*)0x7fff001fed12 = 0x33;
    *(uint8_t*)0x7fff001fed11 = 0x1d;
    *(uint64_t*)0x7fff001fed10 = v10714;

    // 0x1807fdd97: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3633d16e74727c4c;

    // 0x1807fddc7: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10877;

    // 0x1807fde05: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0xca;
    *(uint8_t*)0x7fff001fedee = 0x31;
    *(uint8_t*)0x7fff001feded = 0x6;
    *(uint8_t*)0x7fff001fedec = 0x15;
    *(uint8_t*)0x7fff001fedeb = 0x19;
    *(uint8_t*)0x7fff001fedea = 0x5a;
    *(uint8_t*)0x7fff001fede9 = 0xfb;
    *(uint64_t*)0x7fff001fede8 = v9973;

    // 0x1807fde0f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x2a;

    // 0x1807fde1f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10989;

    // 0x1807fde46: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6d4b594cec1e04b;

    // 0x1807fde4c: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1807fde8e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4cd6788a76a63e62;

    // 0x1807fde98: mov dword ptr [rbp - 0x74], r8d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1807fded8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7d2c7690b94d9a6d;

    // 0x1807fdee4: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1807fdef1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11237;

    // 0x1807fdf24: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x74;
    *(uint8_t*)0x7fff001fed1e = 0x71;
    *(uint8_t*)0x7fff001fed1d = 0x97;
    *(uint8_t*)0x7fff001fed1c = 0x2e;
    *(uint8_t*)0x7fff001fed1b = 0xa;
    *(uint8_t*)0x7fff001fed1a = 0xdf;
    *(uint8_t*)0x7fff001fed19 = 0xca;
    *(uint64_t*)0x7fff001fed18 = v11308;

    // 0x1807fdfc5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11495;

    // 0x1807fdfdf: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xe7;
    *(uint8_t*)0x7fff001fed36 = 0xc1;
    *(uint8_t*)0x7fff001fed35 = 0x85;
    *(uint8_t*)0x7fff001fed34 = 0x62;
    *(uint8_t*)0x7fff001fed33 = 0x7d;
    *(uint8_t*)0x7fff001fed32 = 0x25;
    *(uint8_t*)0x7fff001fed31 = 0x5;
    *(uint64_t*)0x7fff001fed30 = v11528;

    // 0x1807fdfec: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11546;

    // 0x1807fe02f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xb4;
    *(uint8_t*)0x7fff001fed3e = 0x8b;
    *(uint8_t*)0x7fff001fed3d = 0xc;
    *(uint8_t*)0x7fff001fed3c = 0x2c;
    *(uint8_t*)0x7fff001fed3b = 0x29;
    *(uint8_t*)0x7fff001fed3a = 0xd6;
    *(uint8_t*)0x7fff001fed39 = 0xaf;
    *(uint64_t*)0x7fff001fed38 = v11621;

    // 0x1807fe039: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1807fe06b: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001ff027 = t635;
    *(uint8_t*)0x7fff001ff026 = t636;
    *(uint8_t*)0x7fff001ff025 = t637;
    *(uint8_t*)0x7fff001ff024 = t638;
    *(uint8_t*)0x7fff001ff023 = t639;
    *(uint8_t*)0x7fff001ff022 = t640;
    *(uint8_t*)0x7fff001ff021 = t641;
    *(uint64_t*)0x7fff001ff020 = v10685;

    // 0x1807fe08f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xf;
    *(uint8_t*)0x7fff001fed46 = 0x77;
    *(uint8_t*)0x7fff001fed45 = 0xbd;
    *(uint8_t*)0x7fff001fed44 = 0x7f;
    *(uint8_t*)0x7fff001fed43 = 0x5c;
    *(uint8_t*)0x7fff001fed42 = 0x43;
    *(uint8_t*)0x7fff001fed41 = 0x8a;
    *(uint64_t*)0x7fff001fed40 = v11741;

    // 0x1807fe09c: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1807fe18f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12043;

    // 0x1807fe1bb: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v12096;

    // 0x1807fe207: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x99e65486334fb094;

    // 0x1807fe242: mov byte ptr [rcx + r15], r13b
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x1807fe289: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12316;

    // 0x1807fe290: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xc0;
    *(uint8_t*)0x7fff001fee1e = 0xbf;
    *(uint8_t*)0x7fff001fee1d = 0xdd;
    *(uint8_t*)0x7fff001fee1c = 0x1c;
    *(uint8_t*)0x7fff001fee1b = 0x25;
    *(uint8_t*)0x7fff001fee1a = 0x4e;
    *(uint8_t*)0x7fff001fee19 = 0xa6;
    *(uint64_t*)0x7fff001fee18 = v12364;

    // 0x1807fe2b7: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12404;

    // 0x1807fe2ea: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12486;

    // 0x1807fe2f5: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12506;

    // 0x1807fe300: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t642;
    *(uint8_t*)0x7fff001fedce = t643;
    *(uint8_t*)0x7fff001fedcd = t644;
    *(uint8_t*)0x7fff001fedcc = t645;
    *(uint8_t*)0x7fff001fedcb = t646;
    *(uint8_t*)0x7fff001fedca = t647;
    *(uint8_t*)0x7fff001fedc9 = t648;
    *(uint64_t*)0x7fff001fedc8 = v12528;

    // 0x1807fe30e: or eax, r10d
    *(bytes<0>*)<sym> = t649;

    // 0x1807fe311: lea r11d, [rsi + r10]
    *(bytes<0>*)<sym> = t649;

    // 0x1807fe322: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t650;
    *(uint8_t*)0x7fff001fee26 = t651;
    *(uint8_t*)0x7fff001fee25 = t652;
    *(uint8_t*)0x7fff001fee24 = t653;
    *(uint8_t*)0x7fff001fee23 = t654;
    *(uint8_t*)0x7fff001fee22 = t655;
    *(uint8_t*)0x7fff001fee21 = t656;
    *(uint64_t*)0x7fff001fee20 = v12576;

    // 0x1807fe338: and ecx, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x1807fe352: lea r14d, [r9 + rbx]
    *(bytes<0>*)<sym> = t658;

    // 0x1807fe356: or r9d, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x1807fe35b: cmp edx, ecx
    *(bytes<0>*)<sym> = t659;

    // 0x1807fe364: cmp r11d, ecx
    *(bytes<0>*)<sym> = t659;

    // 0x1807fe36b: add r14d, edi
    *(bytes<0>*)<sym> = t660;

    // 0x1807fe371: and edx, r8d
    *(bytes<0>*)<sym> = t661;

    // 0x1807fe374: sub r14d, r9d
    *(bytes<0>*)<sym> = t662;

    // 0x1807fe377: sub r14d, r15d
    *(bytes<0>*)<sym> = t663;

    // 0x1807fe37a: and r8d, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x1807fe393: or r13d, r10d
    *(bytes<0>*)<sym> = t665;

    // 0x1807fe398: cmp esi, edx
    *(bytes<0>*)<sym> = t666;

    // 0x1807fe39d: add ebx, edi
    *(bytes<0>*)<sym> = t667;

    // 0x1807fe3a1: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t668;

    // 0x1807fe3ab: and esi, edi
    *(bytes<0>*)<sym> = t669;

    // 0x1807fe3ad: or esi, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x1807fe3b1: cmp r8d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x1807fe3b8: add r9d, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x1807fe3bb: neg r9d
    *(bytes<0>*)<sym> = t673;

    // 0x1807fe3c0: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t674;

    // 0x1807fe3ca: and ecx, r15d
    *(bytes<0>*)<sym> = t675;

    // 0x1807fe3cd: or ecx, edi
    *(bytes<0>*)<sym> = t676;

    // 0x1807fe3cf: add ecx, r13d
    *(bytes<0>*)<sym> = t677;

    // 0x1807fe3d2: add eax, r10d
    *(bytes<0>*)<sym> = t665;

    // 0x1807fe3d5: add eax, esi
    *(bytes<0>*)<sym> = t678;

    // 0x1807fe3d7: sub eax, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x1807fe3f8: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12978;

    // 0x1807fe428: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t680;
    *(uint8_t*)0x7fff001fee06 = t681;
    *(uint8_t*)0x7fff001fee05 = t682;
    *(uint8_t*)0x7fff001fee04 = t683;
    *(uint8_t*)0x7fff001fee03 = t684;
    *(uint8_t*)0x7fff001fee02 = t685;
    *(uint8_t*)0x7fff001fee01 = t686;
    *(uint64_t*)0x7fff001fee00 = v13041;

    // 0x1807fe51c: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = 0xc0;
    *(uint8_t*)0x7fff001fee46 = 0xbf;
    *(uint8_t*)0x7fff001fee45 = 0xdd;
    *(uint8_t*)0x7fff001fee44 = 0x1c;
    *(uint8_t*)0x7fff001fee43 = 0x25;
    *(uint8_t*)0x7fff001fee42 = 0x4e;
    *(uint8_t*)0x7fff001fee41 = 0xa6;
    *(uint64_t*)0x7fff001fee40 = v13337;

    // 0x1807fe523: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t687;
    *(uint8_t*)0x7fff001fee7e = t688;
    *(uint8_t*)0x7fff001fee7d = t689;
    *(uint8_t*)0x7fff001fee7c = t690;
    *(uint8_t*)0x7fff001fee7b = t691;
    *(uint8_t*)0x7fff001fee7a = t692;
    *(uint8_t*)0x7fff001fee79 = t693;
    *(uint64_t*)0x7fff001fee78 = v13352;

    // 0x1807fe527: mov qword ptr [r9 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t694;
    *(uint8_t*)0x7fff001feebe = t695;
    *(uint8_t*)0x7fff001feebd = t696;
    *(uint8_t*)0x7fff001feebc = t697;
    *(uint8_t*)0x7fff001feebb = t698;
    *(uint8_t*)0x7fff001feeba = t699;
    *(uint8_t*)0x7fff001feeb9 = t700;
    *(uint64_t*)0x7fff001feeb8 = v13096;

    // 0x1807fe52b: mov qword ptr [r9 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t701;
    *(uint8_t*)0x7fff001feec6 = t702;
    *(uint8_t*)0x7fff001feec5 = t703;
    *(uint8_t*)0x7fff001feec4 = t704;
    *(uint8_t*)0x7fff001feec3 = t705;
    *(uint8_t*)0x7fff001feec2 = t706;
    *(uint8_t*)0x7fff001feec1 = t707;
    *(uint64_t*)0x7fff001feec0 = v13209;

    // 0x1807fe532: mov qword ptr [r9 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t708;
    *(uint8_t*)0x7fff001feee6 = t709;
    *(uint8_t*)0x7fff001feee5 = t710;
    *(uint8_t*)0x7fff001feee4 = t711;
    *(uint8_t*)0x7fff001feee3 = t712;
    *(uint8_t*)0x7fff001feee2 = t713;
    *(uint8_t*)0x7fff001feee1 = t714;
    *(uint64_t*)0x7fff001feee0 = v13229;

    // 0x1807fe53d: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t715;
    *(uint8_t*)0x7fff001feefe = t716;
    *(uint8_t*)0x7fff001feefd = t717;
    *(uint8_t*)0x7fff001feefc = t718;
    *(uint8_t*)0x7fff001feefb = t719;
    *(uint8_t*)0x7fff001feefa = t720;
    *(uint8_t*)0x7fff001feef9 = t721;
    *(uint64_t*)0x7fff001feef8 = v13398;

    // 0x1807fe544: mov qword ptr [r9 + 0xc8], r12
    *(uint8_t*)0x7fff001fef0f = t722;
    *(uint8_t*)0x7fff001fef0e = t723;
    *(uint8_t*)0x7fff001fef0d = t724;
    *(uint8_t*)0x7fff001fef0c = t725;
    *(uint8_t*)0x7fff001fef0b = t726;
    *(uint8_t*)0x7fff001fef0a = t727;
    *(uint8_t*)0x7fff001fef09 = t728;
    *(uint64_t*)0x7fff001fef08 = v13313;

    // 0x1807fe57f: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t729;
    *(uint8_t*)0x7fff001fef36 = t730;
    *(uint8_t*)0x7fff001fef35 = t731;
    *(uint8_t*)0x7fff001fef34 = t732;
    *(uint8_t*)0x7fff001fef33 = t733;
    *(uint8_t*)0x7fff001fef32 = t734;
    *(uint8_t*)0x7fff001fef31 = t735;
    *(uint64_t*)0x7fff001fef30 = v13465;

    // 0x1807fe594: imul r15d, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x1807fe5bd: mov qword ptr [r9 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t737;
    *(uint8_t*)0x7fff001fef66 = t738;
    *(uint8_t*)0x7fff001fef65 = t739;
    *(uint8_t*)0x7fff001fef64 = t740;
    *(uint8_t*)0x7fff001fef63 = t741;
    *(uint8_t*)0x7fff001fef62 = t742;
    *(uint8_t*)0x7fff001fef61 = t743;
    *(uint64_t*)0x7fff001fef60 = v13540;

    // 0x1807fe628: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13621;

    // 0x1807fe6a8: mov qword ptr [r9 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v13834;

    // 0x1807fe6af: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v13842;

    // 0x1807fe6de: sub r15d, eax
    *(bytes<0>*)<sym> = t744;

    // 0x1807fe6f7: sub ecx, r15d
    *(bytes<0>*)<sym> = t745;

    // 0x1807fe700: add ecx, eax
    *(bytes<0>*)<sym> = t746;

    // 0x1807fe702: mov dword ptr [r9 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint32_t*)0x7fff001fefd8 = v13965;

    // 0x1807fe73e: mov dword ptr [r9 + 0x19c], edx
    *(uint32_t*)0x7fff001fefdc = 0x803f9542;

    // 0x1807fe75a: mov dword ptr [r9 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x1807fe765: mov dword ptr [r9 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x704f2932;

    // 0x1807fe780: mov qword ptr [r9 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14136;

    // 0x1803b20f2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1803b20f7;

    // 0x1803b20ff: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2104;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t750;
    *(uint8_t*)0x7fff001feff6 = t751;
    *(uint8_t*)0x7fff001feff5 = t752;
    *(uint8_t*)0x7fff001feff4 = t753;
    *(uint8_t*)0x7fff001feff3 = t754;
    *(uint8_t*)0x7fff001feff2 = t755;
    *(uint8_t*)0x7fff001feff1 = t756;
    *(uint64_t*)0x7fff001feff0 = v14366;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t757;
    *(uint8_t*)0x7fff001fefee = t758;
    *(uint8_t*)0x7fff001fefed = t759;
    *(uint8_t*)0x7fff001fefec = t760;
    *(uint8_t*)0x7fff001fefeb = t761;
    *(uint8_t*)0x7fff001fefea = t762;
    *(uint8_t*)0x7fff001fefe9 = t763;
    *(uint64_t*)0x7fff001fefe8 = v14370;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v14390;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14380;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t771;
    *(uint8_t*)0x7fff001fefd6 = t772;
    *(uint8_t*)0x7fff001fefd5 = t773;
    *(uint8_t*)0x7fff001fefd4 = t774;
    *(uint8_t*)0x7fff001fefd3 = t775;
    *(uint8_t*)0x7fff001fefd2 = t776;
    *(uint8_t*)0x7fff001fefd1 = t777;
    *(uint64_t*)0x7fff001fefd0 = v14386;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t778;
    *(uint8_t*)0x7fff001fefce = t779;
    *(uint8_t*)0x7fff001fefcd = t780;
    *(uint8_t*)0x7fff001fefcc = t781;
    *(uint8_t*)0x7fff001fefcb = t782;
    *(uint8_t*)0x7fff001fefca = t783;
    *(uint8_t*)0x7fff001fefc9 = t784;
    *(uint64_t*)0x7fff001fefc8 = v14344;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t785;
    *(uint8_t*)0x7fff001fefc6 = t786;
    *(uint8_t*)0x7fff001fefc5 = t787;
    *(uint8_t*)0x7fff001fefc4 = t788;
    *(uint8_t*)0x7fff001fefc3 = t789;
    *(uint8_t*)0x7fff001fefc2 = t790;
    *(uint8_t*)0x7fff001fefc1 = t791;
    *(uint64_t*)0x7fff001fefc0 = v14400;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t792;
    *(uint8_t*)0x7fff001fefbe = t793;
    *(uint8_t*)0x7fff001fefbd = t794;
    *(uint8_t*)0x7fff001fefbc = t795;
    *(uint8_t*)0x7fff001fefbb = t796;
    *(uint8_t*)0x7fff001fefba = t797;
    *(uint8_t*)0x7fff001fefb9 = t798;
    *(uint64_t*)0x7fff001fefb8 = v14378;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t799;
    *(uint8_t*)0x7fff001fef42 = t800;
    *(uint8_t*)0x7fff001fef41 = t801;
    *(uint32_t*)0x7fff001fef40 = t802;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t799;
    *(uint8_t*)0x7fff001fef7e = t800;
    *(uint8_t*)0x7fff001fef7d = t801;
    *(uint8_t*)0x7fff001fef7c = t803;
    *(uint32_t*)0x7fff001fef7c = t802;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;
```
