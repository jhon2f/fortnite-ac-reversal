# Devirtualized pseudocode — chain driver_1404009d0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404009d0` |
| seed | `0xb817f97726c147c8` |
| insns_emulated | `1501` |
| expected_insns | `1440` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403c82f5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1298 |
| raw mem_writes | 1873 |
| stmts after lifting | 3171 |
| constant-only writes before fold | 1729 |
| constant-only writes after fold  | 1729 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 1239 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3159 - v3146)
    t2 = (v3163 + v3139)
    t3 = (v3179 + v3171)
    t4 = (v3688 - v3686)
    t5 = (v3835 ^ v3833)
    t6 = (v3837 * v3833)
    t7 = (v3848 >> 0x3c)
    t8 = (v3857 >> 0x20)
    t9 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
   t10 = (v3866 ^ v3844)
   t11 = (v3884 * v3833)
   t12 = (v3897 ^ v3895)
   t13 = (v3899 * v3895)
   t14 = (v3910 >> 0x3c)
   t15 = (v3919 >> 0x20)
   t16 = (v3921 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t17 = (v3928 ^ v3906)
   t18 = (v3935 * v3895)
   t19 = (v3891 ^ v3942)
   t20 = (v3955 ^ v3953)
   t21 = (v3957 * v3953)
   t22 = (v3968 >> 0x3c)
   t23 = (v3977 >> 0x20)
   t24 = (v3979 >> (zext<64>(extract<7:0>(v3970)) & 0x3f))
   t25 = (v3993 ^ v3946)
   t26 = (v3986 ^ v3964)
   t27 = (v4013 * v3953)
   t28 = (v4020 ^ v3942)
   t29 = (v4031 ^ v4024)
   t30 = (v3995 | v4040)
   t31 = concat(0x0, ((v4117 == 1) ? 0x1 : 0x0))
   t32 = (v4123 ^ v4121)
   t33 = (v4125 * v4121)
   t34 = (v4136 >> 0x3c)
   t35 = (v4145 >> 0x20)
   t36 = (v4147 >> (zext<64>(extract<7:0>(v4138)) & 0x3f))
   t37 = (v4154 ^ v4132)
   t38 = (v4219 * v4121)
   t39 = (v4226 ^ v3942)
   t40 = (v4246 ^ v4239)
   t41 = concat(0x0, ((v4253 == 1) ? 0x1 : 0x0))
   t42 = (v4294 ^ v4292)
   t43 = (v4296 * v4292)
   t44 = (v4307 >> 0x3c)
   t45 = (v4316 >> 0x20)
   t46 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t47 = (v4325 ^ v4303)
   t48 = (v4332 * v4292)
   t49 = (v4339 ^ v3942)
   t50 = (v4379 + v4371)
   t51 = (v4391 ^ v4389)
   t52 = (v4393 * v4389)
   t53 = (v4404 >> 0x3c)
   t54 = (v4413 >> 0x20)
   t55 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t56 = (v4422 ^ v4400)
   t57 = (v4441 * v4389)
   t58 = (v4454 ^ v4452)
   t59 = (v4456 * v4452)
   t60 = (v4467 >> 0x3c)
   t61 = (v4476 >> 0x20)
   t62 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t63 = (v4485 ^ v4463)
   t64 = (v4492 * v4452)
   t65 = (v4499 ^ v4448)
   t66 = (v4510 ^ v4503)
   t67 = (v3942 ^ v4448)
   t68 = (v4526 ^ v4519)
   t69 = (v4528 | v4512)
   t70 = concat(0x0, ((v4580 == 1) ? 0x1 : 0x0))
   t71 = (v4586 ^ v4584)
   t72 = (v4588 * v4584)
   t73 = (v4599 >> 0x3c)
   t74 = (v4608 >> 0x20)
   t75 = (v4610 >> (zext<64>(extract<7:0>(v4601)) & 0x3f))
   t76 = (v4617 ^ v4595)
   t77 = (v4631 * v4584)
   t78 = (v4638 ^ v4448)
   t79 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
   t80 = (v3831 ^ v4670)
   t81 = (v4672 * v4670)
   t82 = (v4683 >> 0x3c)
   t83 = (v4692 >> 0x20)
   t84 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t85 = (v4701 ^ v4679)
   t86 = (v4728 * v4670)
   t87 = (v4735 ^ v4448)
   t88 = (v4775 + v4767)
   t89 = (v5334 - v5327)
   t90 = (v5344 + v5336)
   t91 = (v5354 | v3995)
   t92 = (v5356 | v4033)
   t93 = concat(0x0, ((v5383 == 0) ? 0x1 : 0x0))
   t94 = (v5448 + v4343)
   t95 = concat(0x0, (((v5383 == 0) ? 0x1 : 0x0) | 0x1))
   t96 = concat(0x0, ((((v5383 == 0) ? 0x1 : 0x0) | 0x1) & 0xe1))
   t97 = zext<?>(v5556)
   t98 = (v5346 * v5559)
   t99 = (v5415 + v5566)
  t100 = (v5604 + v3146)
  t101 = (v5614 * v5606)
  t102 = (v5625 - v5621)
  t103 = (v5621 + v2992)
  t104 = (v5699 * v5559)
  t105 = (v5721 + v5707)
  t106 = (v5500 + v4739)
  t107 = (v5842 + v5834)
  t108 = zext<?>(v6150)
  t109 = zext<?>(v6211)
  t110 = zext<?>(v6302)
  t111 = zext<?>(v6363)
  t112 = zext<?>(v6394)
  t113 = zext<?>(v6425)
  t114 = zext<?>(v6606)
  t115 = zext<?>(v6697)
  t116 = zext<?>(v6758)
  t117 = zext<?>(v6849)
  t118 = (v7340 - v7327)
  t119 = (v7344 + v7320)
  t120 = (v7360 + v7352)
  t121 = (v7542 ^ v7540)
  t122 = (v7544 * v7540)
  t123 = (v7555 >> 0x3c)
  t124 = (v7564 >> 0x20)
  t125 = (v7566 >> (zext<64>(extract<7:0>(v7557)) & 0x3f))
  t126 = (v7584 ^ v7580)
  t127 = (v7586 * v7580)
  t128 = (v7597 >> 0x3c)
  t129 = (v7606 >> 0x20)
  t130 = (v7608 >> (zext<64>(extract<7:0>(v7599)) & 0x3f))
  t131 = (v7573 ^ v7551)
  t132 = (v7622 * v7540)
  t133 = (v7615 ^ v7593)
  t134 = (v7633 * v7580)
  t135 = (v7629 ^ v7640)
  t136 = (v7651 + v7644)
  t137 = (v7665 ^ v7661)
  t138 = (v7667 * v7661)
  t139 = (v7678 >> 0x3c)
  t140 = (v7687 >> 0x20)
  t141 = (v7689 >> (zext<64>(extract<7:0>(v7680)) & 0x3f))
  t142 = (v7696 ^ v7674)
  t143 = (v7703 * v7661)
  t144 = (v7710 ^ v7640)
  t145 = (v7721 ^ v7714)
  t146 = (v7732 ^ v7730)
  t147 = (v7745 * v7730)
  t148 = (v7756 >> 0x3c)
  t149 = (v7765 >> 0x20)
  t150 = (v7767 >> (zext<64>(extract<7:0>(v7758)) & 0x3f))
  t151 = (v7774 ^ v7752)
  t152 = (v7781 * v7730)
  t153 = (v7788 ^ v7640)
  t154 = (v7799 ^ v7792)
  t155 = (v7869 - v7867)
  t156 = (v7871 - v7863)
  t157 = (v7863 + v7867)
  t158 = (v7801 | v7723)
  t159 = concat(0x0, ((v7933 == 1) ? 0x1 : 0x0))
  t160 = (v7663 ^ v7937)
  t161 = (v7939 * v7937)
  t162 = (v7950 >> 0x3c)
  t163 = (v7959 >> 0x20)
  t164 = (v7961 >> (zext<64>(extract<7:0>(v7952)) & 0x3f))
  t165 = (v7968 ^ v7946)
  t166 = (v7975 * v7937)
  t167 = (v7982 ^ v7640)
  t168 = concat(0x0, ((v8008 == 1) ? 0x1 : 0x0))
  t169 = (v8016 ^ v8014)
  t170 = (v8018 * v8014)
  t171 = (v8029 >> 0x3c)
  t172 = (v8038 >> 0x20)
  t173 = (v8040 >> (zext<64>(extract<7:0>(v8031)) & 0x3f))
  t174 = zext<?>(v8054)
  t175 = (v8055 * v7653)
  t176 = (v8047 ^ v8025)
  t177 = (v8066 * v8014)
  t178 = (v8079 ^ v8077)
  t179 = (v8081 * v8077)
  t180 = (v8092 >> 0x3c)
  t181 = (v8101 >> 0x20)
  t182 = (v8103 >> (zext<64>(extract<7:0>(v8094)) & 0x3f))
  t183 = (v8110 ^ v8088)
  t184 = (v8117 * v8077)
  t185 = (v8073 ^ v8124)
  t186 = (v8137 ^ v8135)
  t187 = (v8139 * v8135)
  t188 = (v8150 >> 0x3c)
  t189 = (v8159 >> 0x20)
  t190 = (v8161 >> (zext<64>(extract<7:0>(v8152)) & 0x3f))
  t191 = (v8175 ^ v8128)
  t192 = (v8168 ^ v8146)
  t193 = (v8195 * v8135)
  t194 = (v8202 ^ v8124)
  t195 = (v8213 ^ v8206)
  t196 = (v8259 - v8062)
  t197 = (v8261 + 0x73379)
  t198 = (v8177 | v8222)
  t199 = concat(0x0, ((v8299 == 1) ? 0x1 : 0x0))
  t200 = (v8305 ^ v8303)
  t201 = (v8307 * v8303)
  t202 = (v8318 >> 0x3c)
  t203 = (v8327 >> 0x20)
  t204 = (v8329 >> (zext<64>(extract<7:0>(v8320)) & 0x3f))
  t205 = (v8336 ^ v8314)
  t206 = (v8401 * v8303)
  t207 = concat(0x0, (0x1 & ((v8299 == 1) ? 0x1 : 0x0)))
  t208 = (v8408 ^ v8124)
  t209 = (v8428 ^ v8421)
  t210 = concat(0x0, ((v8435 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v8453)
  t212 = zext<?>(v8456)
  t213 = (v8479 ^ v8477)
  t214 = (v8481 * v8477)
  t215 = (v8492 >> 0x3c)
  t216 = (v8501 >> 0x20)
  t217 = (v8503 >> (zext<64>(extract<7:0>(v8494)) & 0x3f))
  t218 = (v8510 ^ v8488)
  t219 = (v8517 * v8477)
  t220 = (v8524 ^ v8124)
  t221 = (v8290 + v8269)
  t222 = (v8554 - v8546)
  t223 = (v8564 + v8556)
  t224 = (v8576 ^ v8574)
  t225 = (v8578 * v8574)
  t226 = (v8589 >> 0x3c)
  t227 = (v8598 >> 0x20)
  t228 = (v8600 >> (zext<64>(extract<7:0>(v8591)) & 0x3f))
  t229 = (v8566 * v8464)
  t230 = (v8614 + v8546)
  t231 = (v8607 ^ v8585)
  t232 = (v8626 * v8574)
  t233 = (v8639 ^ v8637)
  t234 = (v8641 * v8637)
  t235 = (v8652 >> 0x3c)
  t236 = (v8661 >> 0x20)
  t237 = (v8663 >> (zext<64>(extract<7:0>(v8654)) & 0x3f))
  t238 = (v8670 ^ v8648)
  t239 = (v8677 * v8637)
  t240 = (v8684 ^ v8633)
  t241 = (v8695 ^ v8688)
  t242 = (v8124 ^ v8633)
  t243 = (v8711 ^ v8704)
  t244 = (v8733 - v8618)
  t245 = (v8713 | v8697)
  t246 = concat(0x0, ((v8765 == 1) ? 0x1 : 0x0))
  t247 = (v8771 ^ v8769)
  t248 = (v8773 * v8769)
  t249 = (v8784 >> 0x3c)
  t250 = (v8793 >> 0x20)
  t251 = (v8795 >> (zext<64>(extract<7:0>(v8786)) & 0x3f))
  t252 = concat(0x0, (((v8765 == 1) ? 0x1 : 0x0) & 0x1))
  t253 = (v8802 ^ v8780)
  t254 = (v8816 * v8769)
  t255 = (v8823 ^ v8633)
  t256 = concat(0x0, ((v8849 == 1) ? 0x1 : 0x0))
  t257 = (v8012 ^ v8855)
  t258 = (v8857 * v8855)
  t259 = (v8868 >> 0x3c)
  t260 = (v8877 >> 0x20)
  t261 = (v8879 >> (zext<64>(extract<7:0>(v8870)) & 0x3f))
  t262 = zext<?>(v8894)
  t263 = zext<?>(v8897)
  t264 = (v8886 ^ v8864)
  t265 = (v8916 * v8855)
  t266 = (v8923 ^ v8633)
  t267 = (v8945 - v8618)
  t268 = (v8947 - v8756)
  t269 = (v8963 + v8955)
  t270 = (v8965 * v8898)
  t271 = (v9002 ^ v8998)
  t272 = (v9004 * v8998)
  t273 = (v9015 >> 0x3c)
  t274 = (v9024 >> 0x20)
  t275 = (v9026 >> (zext<64>(extract<7:0>(v9017)) & 0x3f))
  t276 = (v9033 ^ v9011)
  t277 = (v9074 * v8998)
  t278 = (v9087 ^ v9085)
  t279 = (v9091 * v9085)
  t280 = (v9102 >> 0x3c)
  t281 = (v9111 >> 0x20)
  t282 = (v9113 >> (zext<64>(extract<7:0>(v9104)) & 0x3f))
  t283 = (v9120 ^ v9098)
  t284 = (v9127 * v9085)
  t285 = (v9081 ^ v9134)
  t286 = (v9147 ^ v9145)
  t287 = (v9149 * v9145)
  t288 = (v9160 >> 0x3c)
  t289 = (v9169 >> 0x20)
  t290 = (v9171 >> (zext<64>(extract<7:0>(v9162)) & 0x3f))
  t291 = (v9185 ^ v9138)
  t292 = (v9178 ^ v9156)
  t293 = (v9194 * v9145)
  t294 = (v9201 ^ v9134)
  t295 = (v9212 ^ v9205)
  t296 = (v8756 + v8973)
  t297 = (v9232 + v8618)
  t298 = (v9242 - v9234)
  t299 = (v9214 | v9187)
  t300 = concat(extract<63:8>(v9205), ((v9261 == 1) ? 0x1 : 0x0))
  t301 = (v9269 ^ v9265)
  t302 = (v9271 * v9265)
  t303 = (v9282 >> 0x3c)
  t304 = (v9291 >> 0x20)
  t305 = (v9293 >> (zext<64>(extract<7:0>(v9284)) & 0x3f))
  t306 = (v9300 ^ v9278)
  t307 = (v9307 * v9265)
  t308 = concat(0x0, (0x1 & ((v9261 == 1) ? 0x1 : 0x0)))
  t309 = (v9314 ^ v9134)
  t310 = concat(0x0, ((v9347 == 1) ? 0x1 : 0x0))
  t311 = (v9267 ^ v9353)
  t312 = (v9355 * v9353)
  t313 = (v9366 >> 0x3c)
  t314 = (v9375 >> 0x20)
  t315 = (v9377 >> (zext<64>(extract<7:0>(v9368)) & 0x3f))
  t316 = zext<?>(v9392)
  t317 = zext<?>(v9395)
  t318 = (v9384 ^ v9362)
  t319 = (v9403 * v9353)
  t320 = (v9410 ^ v9134)
  t321 = (v9414 - v8618)
  t322 = (v9421 - v8756)
  t323 = (v9429 - v8973)
  t324 = (v9437 - v9252)
  t325 = (v9453 + v9445)
  t326 = (v9234 + v9463)
  t327 = (v9465 + v9252)
  t328 = (v9455 * v9396)
  t329 = (v9473 + v9485)
  t330 = (v9487 + v9481)
  t331 = (v9525 - v9518)
  t332 = (v9535 + v9527)
  t333 = (v9545 | v8177)
  t334 = concat(extract<63:8>(v9445), 0x0)
  t335 = (v9547 | v8215)
  t336 = concat(0xa5c1abdbfe026f, ((v9574 == 0) ? 0x1 : 0x0))
  t337 = (v9396 | v9230)
  t338 = (v9639 + v8528)
  t339 = concat(0xa5c1abdbfe026f, (((v9574 == 0) ? 0x1 : 0x0) & 0xf0))
  t340 = (v9647 * v8457)
  t341 = (v9683 - v9669)
  t342 = (v9699 + v9691)
  t343 = (v9709 | v9715)
  t344 = (v9737 | v9717)
  t345 = zext<?>(v9747)
  t346 = (v9739 | v9748)
  t347 = (v9537 * v9750)
  t348 = (v9606 + v9757)
  t349 = (v9795 + v7327)
  t350 = (v9748 | v9717)
  t351 = (v9805 * v9797)
  t352 = (v9816 - v9812)
  t353 = (v9812 + v7173)
  t354 = (v9818 * v9724)
  t355 = (v9826 + v9834)
  t356 = (v9870 - v9868)
  t357 = (v9872 - v9861)
  t358 = (v9888 + v9880)
  t359 = (v9890 * v9750)
  t360 = (v9912 + v9898)
  t361 = (v9952 * v9960)
  t362 = (v9962 + v9950)
  t363 = (v9966 - v9962)
  t364 = (v9984 + v9976)
  t365 = (v9986 * v9717)
  t366 = (v9994 + v9974)
  t367 = (v9691 + v8927)
  t368 = (v10017 - v9711)
  t369 = (v10033 + v10025)
  t370 = (v10035 * v9715)
  t371 = (v9669 + v9616)
  t372 = (v10047 + v9711)
  t373 = (v10063 + v10055)
  t374 = (v10065 + v10043)
  t375 = (v9675 + v8062)
  t376 = (v10135 * v9960)
  t377 = (v10121 - v10143)
  t378 = (v10155 + v10147)
  t379 = (v10157 * v9717)
  t380 = (v10147 - v10165)
  t381 = (v10179 + v10177)
  t382 = (v10181 * v9602)
  t383 = (v10193 + v10143)
  t384 = (v10201 + v10165)
  t385 = (v10209 + v10189)
  t386 = (v10225 + v10217)
  t387 = (v10227 + v9495)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2050)
  t396 = extract<55:48>(v2050)
  t397 = extract<47:40>(v2050)
  t398 = extract<39:32>(v2050)
  t399 = extract<31:24>(v2050)
  t400 = extract<23:16>(v2050)
  t401 = extract<15:8>(v2050)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2058)
  t410 = extract<55:48>(v2058)
  t411 = extract<47:40>(v2058)
  t412 = extract<39:32>(v2058)
  t413 = extract<31:24>(v2058)
  t414 = extract<23:16>(v2058)
  t415 = extract<15:8>(v2058)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v2403)
  t452 = extract<55:48>(v2403)
  t453 = extract<47:40>(v2403)
  t454 = extract<39:32>(v2403)
  t455 = extract<31:24>(v2403)
  t456 = extract<23:16>(v2403)
  t457 = extract<15:8>(v2403)
  t458 = extract<63:56>(v2059)
  t459 = extract<55:48>(v2059)
  t460 = extract<47:40>(v2059)
  t461 = extract<39:32>(v2059)
  t462 = extract<31:24>(v2059)
  t463 = extract<23:16>(v2059)
  t464 = extract<15:8>(v2059)
  t465 = extract<63:56>(v2049)
  t466 = extract<55:48>(v2049)
  t467 = extract<47:40>(v2049)
  t468 = extract<39:32>(v2049)
  t469 = extract<31:24>(v2049)
  t470 = extract<23:16>(v2049)
  t471 = extract<15:8>(v2049)
  t472 = extract<63:56>(v3146)
  t473 = extract<55:48>(v3146)
  t474 = extract<47:40>(v3146)
  t475 = extract<39:32>(v3146)
  t476 = extract<31:24>(v3146)
  t477 = extract<23:16>(v3146)
  t478 = extract<15:8>(v3146)
  t479 = extract<63:56>(v3706)
  t480 = extract<55:48>(v3706)
  t481 = extract<47:40>(v3706)
  t482 = extract<39:32>(v3706)
  t483 = extract<31:24>(v3706)
  t484 = extract<23:16>(v3706)
  t485 = extract<15:8>(v3706)
  t486 = extract<63:56>(v3995)
  t487 = extract<55:48>(v3995)
  t488 = extract<47:40>(v3995)
  t489 = extract<39:32>(v3995)
  t490 = extract<31:24>(v3995)
  t491 = extract<23:16>(v3995)
  t492 = extract<15:8>(v3995)
  t493 = extract<63:56>(v4033)
  t494 = extract<55:48>(v4033)
  t495 = extract<47:40>(v4033)
  t496 = extract<39:32>(v4033)
  t497 = extract<31:24>(v4033)
  t498 = extract<23:16>(v4033)
  t499 = extract<15:8>(v4033)
  t500 = extract<63:56>(v4176)
  t501 = extract<55:48>(v4176)
  t502 = extract<47:40>(v4176)
  t503 = extract<39:32>(v4176)
  t504 = extract<31:24>(v4176)
  t505 = extract<23:16>(v4176)
  t506 = extract<15:8>(v4176)
  t507 = extract<63:56>(v3686)
  t508 = extract<55:48>(v3686)
  t509 = extract<47:40>(v3686)
  t510 = extract<39:32>(v3686)
  t511 = extract<31:24>(v3686)
  t512 = extract<23:16>(v3686)
  t513 = extract<15:8>(v3686)
  t514 = extract<63:56>(v4248)
  t515 = extract<55:48>(v4248)
  t516 = extract<47:40>(v4248)
  t517 = extract<39:32>(v4248)
  t518 = extract<31:24>(v4248)
  t519 = extract<23:16>(v4248)
  t520 = extract<15:8>(v4248)
  t521 = extract<63:56>(v4343)
  t522 = extract<55:48>(v4343)
  t523 = extract<47:40>(v4343)
  t524 = extract<39:32>(v4343)
  t525 = extract<31:24>(v4343)
  t526 = extract<23:16>(v4343)
  t527 = extract<15:8>(v4343)
  t528 = (v4642 - v4649)
  t529 = extract<63:56>(v4739)
  t530 = extract<55:48>(v4739)
  t531 = extract<47:40>(v4739)
  t532 = extract<39:32>(v4739)
  t533 = extract<31:24>(v4739)
  t534 = extract<23:16>(v4739)
  t535 = extract<15:8>(v4739)
  t536 = ((((v5383 == 0) ? 0x1 : 0x0) | 0x1) & 0xe1)
  t537 = zext<?>(v5555)
  t538 = extract<63:56>(v5570)
  t539 = extract<55:48>(v5570)
  t540 = extract<47:40>(v5570)
  t541 = extract<39:32>(v5570)
  t542 = extract<31:24>(v5570)
  t543 = extract<23:16>(v5570)
  t544 = extract<15:8>(v5570)
  t545 = extract<63:56>(v5647)
  t546 = extract<55:48>(v5647)
  t547 = extract<47:40>(v5647)
  t548 = extract<39:32>(v5647)
  t549 = extract<31:24>(v5647)
  t550 = extract<23:16>(v5647)
  t551 = extract<15:8>(v5647)
  t552 = extract<63:56>(v5729)
  t553 = extract<55:48>(v5729)
  t554 = extract<47:40>(v5729)
  t555 = extract<39:32>(v5729)
  t556 = extract<31:24>(v5729)
  t557 = extract<23:16>(v5729)
  t558 = extract<15:8>(v5729)
  t559 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t560 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t561 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t562 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t563 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5738, v5739, v5740, v5741, v5742, v5743, v5744, v5745)
  t564 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t565 = concat(v5656, v5657, v5658, v5659, v5660, v5661, v5662, v5663, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t566 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t567 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t568 = concat(v5594, v5595, v5596, v5597, v5598, v5599, v5600, v5601, v5583, v5584, v5585, v5586, v5587, v5588, v5589, v5590)
  t569 = extract<63:56>(v6060)
  t570 = extract<55:48>(v6060)
  t571 = extract<47:40>(v6060)
  t572 = extract<39:32>(v6060)
  t573 = extract<31:24>(v6060)
  t574 = extract<23:16>(v6060)
  t575 = extract<15:8>(v6060)
  t576 = extract<63:56>(v7327)
  t577 = extract<55:48>(v7327)
  t578 = extract<47:40>(v7327)
  t579 = extract<39:32>(v7327)
  t580 = extract<31:24>(v7327)
  t581 = extract<23:16>(v7327)
  t582 = extract<15:8>(v7327)
  t583 = extract<63:56>(v7538)
  t584 = extract<55:48>(v7538)
  t585 = extract<47:40>(v7538)
  t586 = extract<39:32>(v7538)
  t587 = extract<31:24>(v7538)
  t588 = extract<23:16>(v7538)
  t589 = extract<15:8>(v7538)
  t590 = extract<63:56>(v7887)
  t591 = extract<55:48>(v7887)
  t592 = extract<47:40>(v7887)
  t593 = extract<39:32>(v7887)
  t594 = extract<31:24>(v7887)
  t595 = extract<23:16>(v7887)
  t596 = extract<15:8>(v7887)
  t597 = extract<63:56>(v7906)
  t598 = extract<55:48>(v7906)
  t599 = extract<47:40>(v7906)
  t600 = extract<39:32>(v7906)
  t601 = extract<31:24>(v7906)
  t602 = extract<23:16>(v7906)
  t603 = extract<15:8>(v7906)
  t604 = (v7986 - v7993)
  t605 = (extract<31:0>(v8010) & extract<31:0>(v7935))
  t606 = extract<63:56>(v8177)
  t607 = extract<55:48>(v8177)
  t608 = extract<47:40>(v8177)
  t609 = extract<39:32>(v8177)
  t610 = extract<31:24>(v8177)
  t611 = extract<23:16>(v8177)
  t612 = extract<15:8>(v8177)
  t613 = extract<63:56>(v8215)
  t614 = extract<55:48>(v8215)
  t615 = extract<47:40>(v8215)
  t616 = extract<39:32>(v8215)
  t617 = extract<31:24>(v8215)
  t618 = extract<23:16>(v8215)
  t619 = extract<15:8>(v8215)
  t620 = extract<63:56>(v8062)
  t621 = extract<55:48>(v8062)
  t622 = extract<47:40>(v8062)
  t623 = extract<39:32>(v8062)
  t624 = extract<31:24>(v8062)
  t625 = extract<23:16>(v8062)
  t626 = extract<15:8>(v8062)
  t627 = extract<63:56>(v8358)
  t628 = extract<55:48>(v8358)
  t629 = extract<47:40>(v8358)
  t630 = extract<39:32>(v8358)
  t631 = extract<31:24>(v8358)
  t632 = extract<23:16>(v8358)
  t633 = extract<15:8>(v8358)
  t634 = extract<63:56>(v7867)
  t635 = extract<55:48>(v7867)
  t636 = extract<47:40>(v7867)
  t637 = extract<39:32>(v7867)
  t638 = extract<31:24>(v7867)
  t639 = extract<23:16>(v7867)
  t640 = extract<15:8>(v7867)
  t641 = extract<63:56>(v8430)
  t642 = extract<55:48>(v8430)
  t643 = extract<47:40>(v8430)
  t644 = extract<39:32>(v8430)
  t645 = extract<31:24>(v8430)
  t646 = extract<23:16>(v8430)
  t647 = extract<15:8>(v8430)
  t648 = (0x1 & ((v8299 == 1) ? 0x1 : 0x0))
  t649 = zext<?>(v8452)
  t650 = (extract<31:0>(v8450) & v8453)
  t651 = extract<63:56>(v8457)
  t652 = extract<55:48>(v8457)
  t653 = extract<47:40>(v8457)
  t654 = extract<39:32>(v8457)
  t655 = extract<31:24>(v8456)
  t656 = extract<23:16>(v8456)
  t657 = extract<15:8>(v8456)
  t658 = extract<63:56>(v8528)
  t659 = extract<55:48>(v8528)
  t660 = extract<47:40>(v8528)
  t661 = extract<39:32>(v8528)
  t662 = extract<31:24>(v8528)
  t663 = extract<23:16>(v8528)
  t664 = extract<15:8>(v8528)
  t665 = (v8827 - v8834)
  t666 = (((v8765 == 1) ? 0x1 : 0x0) & 0x1)
  t667 = zext<?>(v8893)
  t668 = (extract<31:0>(v8853) & v8894)
  t669 = extract<63:56>(v8898)
  t670 = extract<55:48>(v8898)
  t671 = extract<47:40>(v8898)
  t672 = extract<39:32>(v8898)
  t673 = extract<31:24>(v8897)
  t674 = extract<23:16>(v8897)
  t675 = extract<15:8>(v8897)
  t676 = extract<63:56>(v8927)
  t677 = extract<55:48>(v8927)
  t678 = extract<47:40>(v8927)
  t679 = extract<39:32>(v8927)
  t680 = extract<31:24>(v8927)
  t681 = extract<23:16>(v8927)
  t682 = extract<15:8>(v8927)
  t683 = (v9325 - v9332)
  t684 = (0x1 & ((v9261 == 1) ? 0x1 : 0x0))
  t685 = zext<?>(v9391)
  t686 = (extract<31:0>(v9351) & v9392)
  t687 = extract<63:56>(v9495)
  t688 = extract<55:48>(v9495)
  t689 = extract<47:40>(v9495)
  t690 = extract<39:32>(v9495)
  t691 = extract<31:24>(v9495)
  t692 = extract<23:16>(v9495)
  t693 = extract<15:8>(v9495)
  t694 = extract<63:56>(v9602)
  t695 = extract<55:48>(v9602)
  t696 = extract<47:40>(v9602)
  t697 = extract<39:32>(v9602)
  t698 = extract<31:24>(v9602)
  t699 = extract<23:16>(v9602)
  t700 = extract<15:8>(v9602)
  t701 = (((v9574 == 0) ? 0x1 : 0x0) & 0xf0)
  t702 = zext<?>(v9746)
  t703 = extract<63:56>(v9771)
  t704 = extract<55:48>(v9771)
  t705 = extract<47:40>(v9771)
  t706 = extract<39:32>(v9771)
  t707 = extract<31:24>(v9771)
  t708 = extract<23:16>(v9771)
  t709 = extract<15:8>(v9771)
  t710 = extract<63:56>(v9761)
  t711 = extract<55:48>(v9761)
  t712 = extract<47:40>(v9761)
  t713 = extract<39:32>(v9761)
  t714 = extract<31:24>(v9761)
  t715 = extract<23:16>(v9761)
  t716 = extract<15:8>(v9761)
  t717 = extract<63:56>(v9838)
  t718 = extract<55:48>(v9838)
  t719 = extract<47:40>(v9838)
  t720 = extract<39:32>(v9838)
  t721 = extract<31:24>(v9838)
  t722 = extract<23:16>(v9838)
  t723 = extract<15:8>(v9838)
  t724 = extract<63:56>(v9920)
  t725 = extract<55:48>(v9920)
  t726 = extract<47:40>(v9920)
  t727 = extract<39:32>(v9920)
  t728 = extract<31:24>(v9920)
  t729 = extract<23:16>(v9920)
  t730 = extract<15:8>(v9920)
  t731 = extract<63:56>(v9998)
  t732 = extract<55:48>(v9998)
  t733 = extract<47:40>(v9998)
  t734 = extract<39:32>(v9998)
  t735 = extract<31:24>(v9998)
  t736 = extract<23:16>(v9998)
  t737 = extract<15:8>(v9998)
  t738 = extract<63:56>(v10073)
  t739 = extract<55:48>(v10073)
  t740 = extract<47:40>(v10073)
  t741 = extract<39:32>(v10073)
  t742 = extract<31:24>(v10073)
  t743 = extract<23:16>(v10073)
  t744 = extract<15:8>(v10073)
  t745 = extract<63:56>(v10092)
  t746 = extract<55:48>(v10092)
  t747 = extract<47:40>(v10092)
  t748 = extract<39:32>(v10092)
  t749 = extract<31:24>(v10092)
  t750 = extract<23:16>(v10092)
  t751 = extract<15:8>(v10092)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ccb765: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14291ee30: mov rbp, rsp
    rbp = v2783;

    // 0x14291ee3a: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14291ee42: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x14291ee69: mov rax, rcx
    rax = v2835;

    // 0x14291eea3: mov rcx, rax
    rcx = v2894;

    // 0x14291eea6: mov r9, rax
    r9 = v2894;

    // 0x14291eea9: mov rax, rsi
    rax = v2805;

    // 0x14291eeaf: mov rsi, rcx
    rsi = v2902;

    // 0x14291eec2: imul rdi, rdx
    rdi = v2922;

    // 0x14291eef7: mov rbx, rax
    rbx = v2900;

    // 0x14291ef2c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14291ef3b: mov r8, r9
    r8 = v2898;

    // 0x14291ef55: imul r10, rdx
    r10 = v3102;

    // 0x14291ef59: imul r14, rdx
    r14 = v3083;

    // 0x14291ef71: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14291ef7d: mov rsi, rbx
    rsi = v2990;

    // 0x14291ef80: mov r8, rbx
    r8 = v2990;

    // 0x14291ef83: sub rsi, rdi
    rsi = t1;

    // 0x14291ef86: add rsi, rdx
    rsi = t2;

    // 0x14291ef93: add r9, rsi
    r9 = t3;

    // 0x14291efdc: add rax, rbx
    rax = v3265;

    // 0x14291f011: add rsi, rdx
    rsi = v3319;

    // 0x14291f018: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14291f02a: mov r14, rax
    r14 = v3357;

    // 0x14291f02d: xor r14, rsi
    r14 = v3359;

    // 0x14291f034: mov rcx, r14
    rcx = v3370;

    // 0x14291f03b: mov rbx, r14
    rbx = v3370;

    // 0x14291f04f: mov r11, r12
    r11 = v2673;

    // 0x14291f052: mov r12, rax
    r12 = v3357;

    // 0x14291f055: xor r12, r15
    r12 = v3399;

    // 0x14291f05c: mov rcx, r12
    rcx = v3412;

    // 0x14291f063: mov rdx, r12
    rdx = v3412;

    // 0x14291f095: mov rsi, rax
    rsi = v3357;

    // 0x14291f098: mov r14, rax
    r14 = v3357;

    // 0x14291f09b: xor r14, rbx
    r14 = v3480;

    // 0x14291f0a2: mov rcx, r14
    rcx = v3493;

    // 0x14291f0a9: mov r15, r14
    r15 = v3493;

    // 0x14291f0d4: mov r15, rax
    r15 = v3357;

    // 0x14291f0db: xor r15, rbx
    r15 = v3549;

    // 0x14291f0e2: mov rcx, r15
    rcx = v3571;

    // 0x14291f0e9: mov r12, r15
    r12 = v3571;

    // 0x14291f10a: mov r13, qword ptr [rbp - 0x50]
    r13 = v2972;

    // 0x14291f119: mov rax, qword ptr [r11 + 0x198]
    rax = v2729;

    // 0x14291f12a: mov r13, qword ptr [rbp - 0x20]
    r13 = v2867;

    // 0x14291f132: mov r8, qword ptr [rbp - 0x68]
    r8 = v3146;

    // 0x14291f13d: sub rax, r8
    rax = t4;

    // 0x14291f140: sub rax, r9
    rax = v3690;

    // 0x14291f143: add r9, r8
    r9 = v3686;

    // 0x14291f16b: xor rsi, r14
    rsi = v3756;

    // 0x14291f172: mov rcx, rsi
    rcx = v3765;

    // 0x14291f179: mov r12, rsi
    r12 = v3765;

    // 0x14291f19f: mov rbx, qword ptr [r11 + 0x170]
    rbx = v2049;

    // 0x14291f1b0: mov r12, rbx
    r12 = v3831;

    // 0x14291f1b3: xor r12, r15
    r12 = t5;

    // 0x14291f1b6: imul r12, r15
    r12 = t6;

    // 0x14291f1ba: mov rcx, r12
    rcx = v3844;

    // 0x14291f1bd: shr rcx, 0x3c
    rcx = t7;

    // 0x14291f1c1: mov r14, r12
    r14 = v3844;

    // 0x14291f1c4: shr r14, 0x20
    r14 = t8;

    // 0x14291f1c8: shr r14, cl
    r14 = t9;

    // 0x14291f1d1: xor r14, r12
    r14 = t10;

    // 0x14291f1d4: imul r14, r15
    r14 = t11;

    // 0x14291f1e2: mov r15, rbx
    r15 = v3831;

    // 0x14291f1e5: xor r15, rax
    r15 = t12;

    // 0x14291f1e8: imul r15, rax
    r15 = t13;

    // 0x14291f1ec: mov rcx, r15
    rcx = v3906;

    // 0x14291f1ef: shr rcx, 0x3c
    rcx = t14;

    // 0x14291f1f3: mov rsi, r15
    rsi = v3906;

    // 0x14291f1f6: shr rsi, 0x20
    rsi = t15;

    // 0x14291f1fa: shr rsi, cl
    rsi = t16;

    // 0x14291f1fd: xor rsi, r15
    rsi = t17;

    // 0x14291f200: imul rsi, rax
    rsi = t18;

    // 0x14291f204: xor r14, rsi
    r14 = t19;

    // 0x14291f211: mov r15, rbx
    r15 = v3831;

    // 0x14291f214: xor r15, rax
    r15 = t20;

    // 0x14291f217: imul r15, rax
    r15 = t21;

    // 0x14291f21b: mov rcx, r15
    rcx = v3964;

    // 0x14291f21e: shr rcx, 0x3c
    rcx = t22;

    // 0x14291f222: mov r12, r15
    r12 = v3964;

    // 0x14291f225: shr r12, 0x20
    r12 = t23;

    // 0x14291f229: shr r12, cl
    r12 = t24;

    // 0x14291f236: xor rcx, r14
    rcx = t25;

    // 0x14291f240: xor r12, r15
    r12 = t26;

    // 0x14291f243: imul r12, rax
    r12 = t27;

    // 0x14291f247: xor r12, rsi
    r12 = t28;

    // 0x14291f254: xor rax, r12
    rax = t29;

    // 0x14291f257: mov r14, rax
    r14 = v4033;

    // 0x14291f261: mov r9, qword ptr [rbp - 0x40]
    r9 = v2807;

    // 0x14291f268: mov r11, r13
    r11 = v3680;

    // 0x14291f27f: sub r15, rdx
    r15 = v4077;

    // 0x14291f282: mov r13, rdx
    r13 = v3880;

    // 0x14291f297: or rcx, r14
    rcx = t30;

    // 0x14291f29a: sete al
    rax = t31;

    // 0x14291f2a7: mov rdx, rbx
    rdx = v3831;

    // 0x14291f2aa: xor rdx, r14
    rdx = t32;

    // 0x14291f2ad: imul rdx, r14
    rdx = t33;

    // 0x14291f2b1: mov rcx, rdx
    rcx = v4132;

    // 0x14291f2b4: shr rcx, 0x3c
    rcx = t34;

    // 0x14291f2b8: mov r12, rdx
    r12 = v4132;

    // 0x14291f2bb: shr r12, 0x20
    r12 = t35;

    // 0x14291f2bf: shr r12, cl
    r12 = t36;

    // 0x14291f2c2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3401;

    // 0x14291f2c6: mov rdi, qword ptr [rcx]
    rdi = v2710;

    // 0x14291f2cd: mov rcx, qword ptr [rcx + 8]
    rcx = v2048;

    // 0x14291f2e2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2942;

    // 0x14291f2ea: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2992;

    // 0x14291f2ee: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3022;

    // 0x14291f2f6: xor r12, rdx
    r12 = t37;

    // 0x14291f2f9: imul r12, r14
    r12 = t38;

    // 0x14291f2fd: mov rdx, r11
    rdx = v4057;

    // 0x14291f302: xor r12, rsi
    r12 = t39;

    // 0x14291f30f: xor rax, r12
    rax = t40;

    // 0x14291f31e: sete cl
    rcx = t41;

    // 0x14291f326: mov r8, rcx
    r8 = v4272;

    // 0x14291f337: mov rdx, rbx
    rdx = v3831;

    // 0x14291f33a: xor rdx, rax
    rdx = t42;

    // 0x14291f33d: imul rdx, rax
    rdx = t43;

    // 0x14291f341: mov rcx, rdx
    rcx = v4303;

    // 0x14291f344: shr rcx, 0x3c
    rcx = t44;

    // 0x14291f348: mov rdi, rdx
    rdi = v4303;

    // 0x14291f34b: shr rdi, 0x20
    rdi = t45;

    // 0x14291f34f: shr rdi, cl
    rdi = t46;

    // 0x14291f352: xor rdi, rdx
    rdi = t47;

    // 0x14291f355: imul rdi, rax
    rdi = t48;

    // 0x14291f359: xor rdi, rsi
    rdi = t49;

    // 0x14291f360: add r15, r13
    r15 = v4087;

    // 0x14291f363: mov rax, rdi
    rax = v4343;

    // 0x14291f366: sub rax, r15
    rax = v4369;

    // 0x14291f373: add r14, rax
    r14 = t50;

    // 0x14291f380: mov rdi, rbx
    rdi = v3831;

    // 0x14291f383: xor rdi, rdx
    rdi = t51;

    // 0x14291f386: imul rdi, rdx
    rdi = t52;

    // 0x14291f38a: mov rcx, rdi
    rcx = v4400;

    // 0x14291f38d: shr rcx, 0x3c
    rcx = t53;

    // 0x14291f391: mov rax, rdi
    rax = v4400;

    // 0x14291f394: shr rax, 0x20
    rax = t54;

    // 0x14291f398: shr rax, cl
    rax = t55;

    // 0x14291f39f: add r14, r15
    r14 = v4361;

    // 0x14291f3a2: xor rax, rdi
    rax = t56;

    // 0x14291f3a5: imul rax, rdx
    rax = t57;

    // 0x14291f3b3: mov rdi, rbx
    rdi = v3831;

    // 0x14291f3b6: xor rdi, rdx
    rdi = t58;

    // 0x14291f3b9: imul rdi, rdx
    rdi = t59;

    // 0x14291f3bd: mov rcx, rdi
    rcx = v4463;

    // 0x14291f3c0: shr rcx, 0x3c
    rcx = t60;

    // 0x14291f3c4: mov r10, rdi
    r10 = v4463;

    // 0x14291f3c7: shr r10, 0x20
    r10 = t61;

    // 0x14291f3cb: shr r10, cl
    r10 = t62;

    // 0x14291f3ce: xor r10, rdi
    r10 = t63;

    // 0x14291f3d1: imul r10, rdx
    r10 = t64;

    // 0x14291f3d5: xor r10, rax
    r10 = t65;

    // 0x14291f3e2: xor rcx, r10
    rcx = t66;

    // 0x14291f3e5: xor rsi, rax
    rsi = t67;

    // 0x14291f3f2: xor rdx, rsi
    rdx = t68;

    // 0x14291f3f5: mov r8, qword ptr [rbp - 0x10]
    r8 = v2835;

    // 0x14291f3fc: mov r13, r9
    r13 = v4053;

    // 0x14291f40c: sub r12, r14
    r12 = v4548;

    // 0x14291f41b: or rdx, rcx
    rdx = t69;

    // 0x14291f41e: sete sil
    rsi = t70;

    // 0x14291f42c: mov rdi, rbx
    rdi = v3831;

    // 0x14291f42f: xor rdi, rdx
    rdi = t71;

    // 0x14291f432: imul rdi, rdx
    rdi = t72;

    // 0x14291f436: mov rcx, rdi
    rcx = v4595;

    // 0x14291f439: shr rcx, 0x3c
    rcx = t73;

    // 0x14291f43d: mov r15, rdi
    r15 = v4595;

    // 0x14291f440: shr r15, 0x20
    r15 = t74;

    // 0x14291f444: shr r15, cl
    r15 = t75;

    // 0x14291f44a: xor r15, rdi
    r15 = t76;

    // 0x14291f44d: imul r15, rdx
    r15 = t77;

    // 0x14291f451: xor r15, rax
    r15 = t78;

    // 0x14291f463: sete dl
    rdx = t79;

    // 0x14291f466: mov rdi, rdx
    rdi = v4666;

    // 0x14291f473: xor rbx, rdx
    rbx = t80;

    // 0x14291f476: imul rbx, rdx
    rbx = t81;

    // 0x14291f47a: mov rcx, rbx
    rcx = v4679;

    // 0x14291f47d: shr rcx, 0x3c
    rcx = t82;

    // 0x14291f481: mov r8, rbx
    r8 = v4679;

    // 0x14291f484: shr r8, 0x20
    r8 = t83;

    // 0x14291f488: shr r8, cl
    r8 = t84;

    // 0x14291f495: xor r8, rbx
    r8 = t85;

    // 0x14291f498: imul r8, rdx
    r8 = t86;

    // 0x14291f49c: xor r8, rax
    r8 = t87;

    // 0x14291f4a6: mov rax, r8
    rax = v4739;

    // 0x14291f4a9: sub rax, r14
    rax = v4757;

    // 0x14291f4ac: sub rax, r12
    rax = v4759;

    // 0x14291f4b9: add r10, rax
    r10 = t88;

    // 0x14291f4cd: mov rdi, r13
    rdi = v4539;

    // 0x14291f4e1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3357;

    // 0x14291f4e5: mov rbx, rsi
    rbx = v4812;

    // 0x14291f4e8: xor rbx, rax
    rbx = v4810;

    // 0x14291f4ef: mov rcx, rbx
    rcx = v4823;

    // 0x14291f4f6: mov rdx, rbx
    rdx = v4823;

    // 0x14291f50a: mov r8, qword ptr [rbp - 0x48]
    r8 = v2992;

    // 0x14291f50e: mov r15, qword ptr [rbp - 0x30]
    r15 = v3118;

    // 0x14291f516: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3269;

    // 0x14291f51d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3706;

    // 0x14291f524: mov r11, qword ptr [rbp - 0x98]
    r11 = v3725;

    // 0x14291f540: mov r11, rsi
    r11 = v4812;

    // 0x14291f543: mov rax, rsi
    rax = v4812;

    // 0x14291f546: xor r11, r8
    r11 = v4897;

    // 0x14291f54d: mov rcx, r11
    rcx = v4910;

    // 0x14291f554: mov rsi, r11
    rsi = v4910;

    // 0x14291f572: mov r11, rax
    r11 = v4901;

    // 0x14291f575: xor r11, r8
    r11 = v4957;

    // 0x14291f57c: mov rcx, r11
    rcx = v4968;

    // 0x14291f583: mov rbx, r11
    rbx = v4968;

    // 0x14291f5be: add r13, r14
    r13 = v4433;

    // 0x14291f5cb: sub r8, r13
    r8 = v5054;

    // 0x14291f5e2: mov rdi, rax
    rdi = v4901;

    // 0x14291f5e5: mov rdx, rax
    rdx = v4901;

    // 0x14291f5e8: xor rdx, r11
    rdx = v5077;

    // 0x14291f5ef: mov rcx, rdx
    rcx = v5090;

    // 0x14291f5f6: mov rax, rdx
    rax = v5090;

    // 0x14291f61f: mov r11, rdx
    r11 = v5161;

    // 0x14291f62c: xor rdi, rax
    rdi = v5165;

    // 0x14291f633: mov rcx, rdi
    rcx = v5174;

    // 0x14291f63a: mov rbx, rdi
    rbx = v5174;

    // 0x14291f655: sub rbx, r14
    rbx = v5223;

    // 0x14291f658: sub rbx, r12
    rbx = v5230;

    // 0x14291f65b: sub rbx, r10
    rbx = v5238;

    // 0x14291f65e: sub rbx, r8
    rbx = v5246;

    // 0x14291f66e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4163;

    // 0x14291f672: add r13, r10
    r13 = v5272;

    // 0x14291f675: add r13, r8
    r13 = v5274;

    // 0x14291f689: add r13, rax
    r13 = v5296;

    // 0x14291f69a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2807;

    // 0x14291f6a1: mov rax, qword ptr [rbp - 0x90]
    rax = v4176;

    // 0x14291f6a8: sub rax, rcx
    rax = t89;

    // 0x14291f6b5: add rdx, rax
    rdx = t90;

    // 0x14291f6b8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4248;

    // 0x14291f6bf: or rsi, qword ptr [rbp - 0xb0]
    rsi = t91;

    // 0x14291f6c9: mov r8, r12
    r8 = v5325;

    // 0x14291f6d3: or rsi, qword ptr [rbp - 0xb8]
    rsi = t92;

    // 0x14291f6e4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3338;

    // 0x14291f6f0: setne sil
    rsi = t93;

    // 0x14291f6f4: or r11, r15
    r11 = v5042;

    // 0x14291f6f7: mov r12, r11
    r12 = v5404;

    // 0x14291f714: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3050;

    // 0x14291f718: mov r8, r10
    r8 = v5272;

    // 0x14291f72f: add r15, qword ptr [rbp - 0x28]
    r15 = t94;

    // 0x14291f733: or sil, bl
    rsi = t95;

    // 0x14291f736: and sil, al
    rsi = t96;

    // 0x14291f74e: sub r14, r15
    r14 = v5492;

    // 0x14291f75e: mov r8, qword ptr [rbp - 0x20]
    r8 = v4558;

    // 0x14291f766: mov r13, qword ptr [rbp - 0x78]
    r13 = v4710;

    // 0x14291f76a: or r8, r13
    r8 = v5524;

    // 0x14291f76d: mov rax, r12
    rax = v5411;

    // 0x14291f774: mov rbx, r12
    rbx = v5411;

    // 0x14291f777: or rbx, r8
    rbx = v5526;

    // 0x14291f77a: movzx esi, sil
    rsi = t97;

    // 0x14291f77e: or rbx, rsi
    rbx = v5557;

    // 0x14291f781: imul rdx, rbx
    rdx = t98;

    // 0x14291f785: add rdi, rdx
    rdi = t99;

    // 0x14291f788: mov r12, qword ptr [rbp - 0x60]
    r12 = v3401;

    // 0x14291f78c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5304;

    // 0x14291f799: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3629;

    // 0x14291f79d: add rcx, qword ptr [rbp - 0x68]
    rcx = t100;

    // 0x14291f7a1: or rsi, r8
    rsi = v5557;

    // 0x14291f7a4: imul rsi, rcx
    rsi = t101;

    // 0x14291f7a8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3661;

    // 0x14291f7af: sub rcx, rsi
    rcx = t102;

    // 0x14291f7b2: add rsi, qword ptr [rbp - 0x48]
    rsi = t103;

    // 0x14291f7ba: add rsi, rcx
    rsi = v5635;

    // 0x14291f7cf: mov rax, qword ptr [rbp - 0x40]
    rax = v2807;

    // 0x14291f7d6: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3161;

    // 0x14291f7dd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3357;

    // 0x14291f7f4: imul rsi, rbx
    rsi = t104;

    // 0x14291f808: add rdi, rsi
    rdi = t105;

    // 0x14291f82a: mov rax, qword ptr [rbp - 0x38]
    rax = v5389;

    // 0x14291f82e: sub rsi, rax
    rsi = v5757;

    // 0x14291f831: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4272;

    // 0x14291f839: sub rdx, rax
    rdx = v5750;

    // 0x14291f840: sub rdx, rsi
    rdx = v5775;

    // 0x14291f854: add rsi, rdi
    rsi = v5783;

    // 0x14291f85f: add r14, qword ptr [rbp - 0xa8]
    r14 = t106;

    // 0x14291f866: sub r14, r9
    r14 = v5826;

    // 0x14291f873: add rdx, r14
    rdx = t107;

    // 0x14291f87a: add r15, r11
    r15 = v5425;

    // 0x14291f87d: add r15, r9
    r15 = v5856;

    // 0x14291f88d: add rax, rdx
    rax = v5874;

    // 0x14291f898: add r10, qword ptr [rbp - 0xc8]
    r10 = v5484;

    // 0x14291f8b1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4059;

    // 0x14291f8d4: add rdx, rcx
    rdx = v5934;

    // 0x14291f8e2: sub rcx, rdx
    rcx = v5930;

    // 0x14291f8ef: add rsi, rcx
    rsi = v5964;

    // 0x14291f8f6: sub rcx, rsi
    rcx = v5956;

    // 0x14291f8f9: mov rdi, rcx
    rdi = v5978;

    // 0x14291f906: add rcx, rdi
    rcx = v5988;

    // 0x14291f90e: add rax, qword ptr [rbp - 0x70]
    rax = v3050;

    // 0x14291f912: add rax, rdx
    rax = v6002;

    // 0x14291f915: add rax, rsi
    rax = v6010;

    // 0x14291f918: add rax, rcx
    rax = v6018;

    // 0x14291f933: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5882;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5901;

    // 0x14038d65a: mov rsp, r12
    rsp = v5578;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t108;
    zmm0 = t109;
    zmm0 = t110;
    zmm0 = t111;
    zmm0 = t112;
    zmm0 = t113;
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;

    // 0x14038d691: mov r12, rsp
    r12 = v6872;

    // 0x14291ee30: mov rbp, rsp
    rbp = v6964;

    // 0x14291ee42: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v6925;

    // 0x14291ee69: mov rax, rcx
    rax = v7016;

    // 0x14291eea3: mov rcx, rax
    rcx = v7075;

    // 0x14291eea6: mov r9, rax
    r9 = v7075;

    // 0x14291eea9: mov rax, rsi
    rax = v6986;

    // 0x14291eeaf: mov rsi, rcx
    rsi = v7083;

    // 0x14291eec2: imul rdi, rdx
    rdi = v7103;

    // 0x14291eef7: mov rbx, rax
    rbx = v7081;

    // 0x14291ef3b: mov r8, r9
    r8 = v7079;

    // 0x14291ef55: imul r10, rdx
    r10 = v7283;

    // 0x14291ef59: imul r14, rdx
    r14 = v7264;

    // 0x14291ef71: mov rdi, qword ptr [r12 + 0x88]
    rdi = v5647;

    // 0x14291ef7d: mov rsi, rbx
    rsi = v7171;

    // 0x14291ef80: mov r8, rbx
    r8 = v7171;

    // 0x14291ef83: sub rsi, rdi
    rsi = t118;

    // 0x14291ef86: add rsi, rdx
    rsi = t119;

    // 0x14291ef93: add r9, rsi
    r9 = t120;

    // 0x14291efd8: imul rbx, r13
    rbx = v7417;

    // 0x14291f003: imul rdx, r13
    rdx = v7488;

    // 0x14291f018: mov rax, qword ptr [r12 + 0xf0]
    rax = v5729;

    // 0x14291f02a: mov r14, rax
    r14 = v7538;

    // 0x14291f02d: xor r14, rsi
    r14 = t121;

    // 0x14291f030: imul r14, rsi
    r14 = t122;

    // 0x14291f034: mov rcx, r14
    rcx = v7551;

    // 0x14291f037: shr rcx, 0x3c
    rcx = t123;

    // 0x14291f03b: mov rbx, r14
    rbx = v7551;

    // 0x14291f03e: shr rbx, 0x20
    rbx = t124;

    // 0x14291f042: shr rbx, cl
    rbx = t125;

    // 0x14291f04f: mov r11, r12
    r11 = v6881;

    // 0x14291f052: mov r12, rax
    r12 = v7538;

    // 0x14291f055: xor r12, r15
    r12 = t126;

    // 0x14291f058: imul r12, r15
    r12 = t127;

    // 0x14291f05c: mov rcx, r12
    rcx = v7593;

    // 0x14291f05f: shr rcx, 0x3c
    rcx = t128;

    // 0x14291f063: mov rdx, r12
    rdx = v7593;

    // 0x14291f066: shr rdx, 0x20
    rdx = t129;

    // 0x14291f06a: shr rdx, cl
    rdx = t130;

    // 0x14291f06d: xor rbx, r14
    rbx = t131;

    // 0x14291f070: imul rbx, rsi
    rbx = t132;

    // 0x14291f074: xor rdx, r12
    rdx = t133;

    // 0x14291f077: imul rdx, r15
    rdx = t134;

    // 0x14291f07b: xor rbx, rdx
    rbx = t135;

    // 0x14291f088: add rdi, rbx
    rdi = t136;

    // 0x14291f095: mov rsi, rax
    rsi = v7538;

    // 0x14291f098: mov r14, rax
    r14 = v7538;

    // 0x14291f09b: xor r14, rbx
    r14 = t137;

    // 0x14291f09e: imul r14, rbx
    r14 = t138;

    // 0x14291f0a2: mov rcx, r14
    rcx = v7674;

    // 0x14291f0a5: shr rcx, 0x3c
    rcx = t139;

    // 0x14291f0a9: mov r15, r14
    r15 = v7674;

    // 0x14291f0ac: shr r15, 0x20
    r15 = t140;

    // 0x14291f0b0: shr r15, cl
    r15 = t141;

    // 0x14291f0b3: xor r15, r14
    r15 = t142;

    // 0x14291f0b6: imul r15, rbx
    r15 = t143;

    // 0x14291f0ba: xor r15, rdx
    r15 = t144;

    // 0x14291f0c7: xor r14, r15
    r14 = t145;

    // 0x14291f0d4: mov r15, rax
    r15 = v7538;

    // 0x14291f0db: xor r15, rbx
    r15 = t146;

    // 0x14291f0de: imul r15, rbx
    r15 = t147;

    // 0x14291f0e2: mov rcx, r15
    rcx = v7752;

    // 0x14291f0e5: shr rcx, 0x3c
    rcx = t148;

    // 0x14291f0e9: mov r12, r15
    r12 = v7752;

    // 0x14291f0ec: shr r12, 0x20
    r12 = t149;

    // 0x14291f0f0: shr r12, cl
    r12 = t150;

    // 0x14291f0f3: xor r12, r15
    r12 = t151;

    // 0x14291f0f6: imul r12, rbx
    r12 = t152;

    // 0x14291f0fa: xor r12, rdx
    r12 = t153;

    // 0x14291f107: xor rcx, r12
    rcx = t154;

    // 0x14291f10a: mov r13, qword ptr [rbp - 0x50]
    r13 = v7153;

    // 0x14291f120: add rax, r13
    rax = v7810;

    // 0x14291f12a: mov r13, qword ptr [rbp - 0x20]
    r13 = v7048;

    // 0x14291f12e: imul r9, r13
    r9 = v7362;

    // 0x14291f132: mov r8, qword ptr [rbp - 0x68]
    r8 = v7327;

    // 0x14291f13d: sub rax, r8
    rax = t155;

    // 0x14291f140: sub rax, r9
    rax = t156;

    // 0x14291f143: add r9, r8
    r9 = t157;

    // 0x14291f14d: imul rax, qword ptr [rbp - 0x10]
    rax = v7879;

    // 0x14291f15b: or rcx, r14
    rcx = t158;

    // 0x14291f15e: sete al
    rax = t159;

    // 0x14291f16b: xor rsi, r14
    rsi = t160;

    // 0x14291f16e: imul rsi, r14
    rsi = t161;

    // 0x14291f172: mov rcx, rsi
    rcx = v7946;

    // 0x14291f175: shr rcx, 0x3c
    rcx = t162;

    // 0x14291f179: mov r12, rsi
    r12 = v7946;

    // 0x14291f17c: shr r12, 0x20
    r12 = t163;

    // 0x14291f180: shr r12, cl
    r12 = t164;

    // 0x14291f183: xor r12, rsi
    r12 = t165;

    // 0x14291f186: imul r12, r14
    r12 = t166;

    // 0x14291f18a: xor r12, rdx
    r12 = t167;

    // 0x14291f19c: sete dl
    rdx = t168;

    // 0x14291f19f: mov rbx, qword ptr [r11 + 0x170]
    rbx = v2049;

    // 0x14291f1b0: mov r12, rbx
    r12 = v8012;

    // 0x14291f1b3: xor r12, r15
    r12 = t169;

    // 0x14291f1b6: imul r12, r15
    r12 = t170;

    // 0x14291f1ba: mov rcx, r12
    rcx = v8025;

    // 0x14291f1bd: shr rcx, 0x3c
    rcx = t171;

    // 0x14291f1c1: mov r14, r12
    r14 = v8025;

    // 0x14291f1c4: shr r14, 0x20
    r14 = t172;

    // 0x14291f1c8: shr r14, cl
    r14 = t173;

    // 0x14291f1cb: and edx, eax
    rdx = t174;

    // 0x14291f1cd: imul rdx, rdi
    rdx = t175;

    // 0x14291f1d1: xor r14, r12
    r14 = t176;

    // 0x14291f1d4: imul r14, r15
    r14 = t177;

    // 0x14291f1e2: mov r15, rbx
    r15 = v8012;

    // 0x14291f1e5: xor r15, rax
    r15 = t178;

    // 0x14291f1e8: imul r15, rax
    r15 = t179;

    // 0x14291f1ec: mov rcx, r15
    rcx = v8088;

    // 0x14291f1ef: shr rcx, 0x3c
    rcx = t180;

    // 0x14291f1f3: mov rsi, r15
    rsi = v8088;

    // 0x14291f1f6: shr rsi, 0x20
    rsi = t181;

    // 0x14291f1fa: shr rsi, cl
    rsi = t182;

    // 0x14291f1fd: xor rsi, r15
    rsi = t183;

    // 0x14291f200: imul rsi, rax
    rsi = t184;

    // 0x14291f204: xor r14, rsi
    r14 = t185;

    // 0x14291f211: mov r15, rbx
    r15 = v8012;

    // 0x14291f214: xor r15, rax
    r15 = t186;

    // 0x14291f217: imul r15, rax
    r15 = t187;

    // 0x14291f21b: mov rcx, r15
    rcx = v8146;

    // 0x14291f21e: shr rcx, 0x3c
    rcx = t188;

    // 0x14291f222: mov r12, r15
    r12 = v8146;

    // 0x14291f225: shr r12, 0x20
    r12 = t189;

    // 0x14291f229: shr r12, cl
    r12 = t190;

    // 0x14291f236: xor rcx, r14
    rcx = t191;

    // 0x14291f240: xor r12, r15
    r12 = t192;

    // 0x14291f243: imul r12, rax
    r12 = t193;

    // 0x14291f247: xor r12, rsi
    r12 = t194;

    // 0x14291f254: xor rax, r12
    rax = t195;

    // 0x14291f257: mov r14, rax
    r14 = v8215;

    // 0x14291f261: mov r9, qword ptr [rbp - 0x40]
    r9 = v6988;

    // 0x14291f268: mov r11, r13
    r11 = v7861;

    // 0x14291f27f: sub r15, rdx
    r15 = t196;

    // 0x14291f282: mov r13, rdx
    r13 = v8062;

    // 0x14291f28c: add r15, 0x73379
    r15 = t197;

    // 0x14291f293: imul r15, rax
    r15 = v8282;

    // 0x14291f297: or rcx, r14
    rcx = t198;

    // 0x14291f29a: sete al
    rax = t199;

    // 0x14291f2a7: mov rdx, rbx
    rdx = v8012;

    // 0x14291f2aa: xor rdx, r14
    rdx = t200;

    // 0x14291f2ad: imul rdx, r14
    rdx = t201;

    // 0x14291f2b1: mov rcx, rdx
    rcx = v8314;

    // 0x14291f2b4: shr rcx, 0x3c
    rcx = t202;

    // 0x14291f2b8: mov r12, rdx
    r12 = v8314;

    // 0x14291f2bb: shr r12, 0x20
    r12 = t203;

    // 0x14291f2bf: shr r12, cl
    r12 = t204;

    // 0x14291f2c2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7582;

    // 0x14291f2c6: mov rdi, qword ptr [rcx]
    rdi = v6904;

    // 0x14291f2cd: mov rcx, qword ptr [rcx + 8]
    rcx = v5570;

    // 0x14291f2e2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7123;

    // 0x14291f2ea: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7173;

    // 0x14291f2ee: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7203;

    // 0x14291f2f6: xor r12, rdx
    r12 = t205;

    // 0x14291f2f9: imul r12, r14
    r12 = t206;

    // 0x14291f2fd: mov rdx, r11
    rdx = v8239;

    // 0x14291f300: and dl, al
    rdx = t207;

    // 0x14291f302: xor r12, rsi
    r12 = t208;

    // 0x14291f30f: xor rax, r12
    rax = t209;

    // 0x14291f31e: sete cl
    rcx = t210;

    // 0x14291f321: movzx eax, dl
    rax = t211;

    // 0x14291f324: and ecx, eax
    rcx = t212;

    // 0x14291f326: mov r8, rcx
    r8 = v8457;

    // 0x14291f337: mov rdx, rbx
    rdx = v8012;

    // 0x14291f33a: xor rdx, rax
    rdx = t213;

    // 0x14291f33d: imul rdx, rax
    rdx = t214;

    // 0x14291f341: mov rcx, rdx
    rcx = v8488;

    // 0x14291f344: shr rcx, 0x3c
    rcx = t215;

    // 0x14291f348: mov rdi, rdx
    rdi = v8488;

    // 0x14291f34b: shr rdi, 0x20
    rdi = t216;

    // 0x14291f34f: shr rdi, cl
    rdi = t217;

    // 0x14291f352: xor rdi, rdx
    rdi = t218;

    // 0x14291f355: imul rdi, rax
    rdi = t219;

    // 0x14291f359: xor rdi, rsi
    rdi = t220;

    // 0x14291f360: add r15, r13
    r15 = t221;

    // 0x14291f363: mov rax, rdi
    rax = v8528;

    // 0x14291f366: sub rax, r15
    rax = t222;

    // 0x14291f373: add r14, rax
    r14 = t223;

    // 0x14291f380: mov rdi, rbx
    rdi = v8012;

    // 0x14291f383: xor rdi, rdx
    rdi = t224;

    // 0x14291f386: imul rdi, rdx
    rdi = t225;

    // 0x14291f38a: mov rcx, rdi
    rcx = v8585;

    // 0x14291f38d: shr rcx, 0x3c
    rcx = t226;

    // 0x14291f391: mov rax, rdi
    rax = v8585;

    // 0x14291f394: shr rax, 0x20
    rax = t227;

    // 0x14291f398: shr rax, cl
    rax = t228;

    // 0x14291f39b: imul r14, r8
    r14 = t229;

    // 0x14291f39f: add r14, r15
    r14 = t230;

    // 0x14291f3a2: xor rax, rdi
    rax = t231;

    // 0x14291f3a5: imul rax, rdx
    rax = t232;

    // 0x14291f3b3: mov rdi, rbx
    rdi = v8012;

    // 0x14291f3b6: xor rdi, rdx
    rdi = t233;

    // 0x14291f3b9: imul rdi, rdx
    rdi = t234;

    // 0x14291f3bd: mov rcx, rdi
    rcx = v8648;

    // 0x14291f3c0: shr rcx, 0x3c
    rcx = t235;

    // 0x14291f3c4: mov r10, rdi
    r10 = v8648;

    // 0x14291f3c7: shr r10, 0x20
    r10 = t236;

    // 0x14291f3cb: shr r10, cl
    r10 = t237;

    // 0x14291f3ce: xor r10, rdi
    r10 = t238;

    // 0x14291f3d1: imul r10, rdx
    r10 = t239;

    // 0x14291f3d5: xor r10, rax
    r10 = t240;

    // 0x14291f3e2: xor rcx, r10
    rcx = t241;

    // 0x14291f3e5: xor rsi, rax
    rsi = t242;

    // 0x14291f3f2: xor rdx, rsi
    rdx = t243;

    // 0x14291f3f5: mov r8, qword ptr [rbp - 0x10]
    r8 = v7016;

    // 0x14291f3fc: mov r13, r9
    r13 = v8235;

    // 0x14291f40c: sub r12, r14
    r12 = t244;

    // 0x14291f417: imul r12, rsi
    r12 = v8735;

    // 0x14291f41b: or rdx, rcx
    rdx = t245;

    // 0x14291f41e: sete sil
    rsi = t246;

    // 0x14291f42c: mov rdi, rbx
    rdi = v8012;

    // 0x14291f42f: xor rdi, rdx
    rdi = t247;

    // 0x14291f432: imul rdi, rdx
    rdi = t248;

    // 0x14291f436: mov rcx, rdi
    rcx = v8780;

    // 0x14291f439: shr rcx, 0x3c
    rcx = t249;

    // 0x14291f43d: mov r15, rdi
    r15 = v8780;

    // 0x14291f440: shr r15, 0x20
    r15 = t250;

    // 0x14291f444: shr r15, cl
    r15 = t251;

    // 0x14291f447: and sil, r8b
    rsi = t252;

    // 0x14291f44a: xor r15, rdi
    r15 = t253;

    // 0x14291f44d: imul r15, rdx
    r15 = t254;

    // 0x14291f451: xor r15, rax
    r15 = t255;

    // 0x14291f463: sete dl
    rdx = t256;

    // 0x14291f466: mov rdi, rdx
    rdi = v8851;

    // 0x14291f473: xor rbx, rdx
    rbx = t257;

    // 0x14291f476: imul rbx, rdx
    rbx = t258;

    // 0x14291f47a: mov rcx, rbx
    rcx = v8864;

    // 0x14291f47d: shr rcx, 0x3c
    rcx = t259;

    // 0x14291f481: mov r8, rbx
    r8 = v8864;

    // 0x14291f484: shr r8, 0x20
    r8 = t260;

    // 0x14291f488: shr r8, cl
    r8 = t261;

    // 0x14291f48b: movzx ecx, sil
    rcx = t262;

    // 0x14291f48f: and edi, ecx
    rdi = t263;

    // 0x14291f495: xor r8, rbx
    r8 = t264;

    // 0x14291f498: imul r8, rdx
    r8 = t265;

    // 0x14291f49c: xor r8, rax
    r8 = t266;

    // 0x14291f4a6: mov rax, r8
    rax = v8927;

    // 0x14291f4a9: sub rax, r14
    rax = t267;

    // 0x14291f4ac: sub rax, r12
    rax = t268;

    // 0x14291f4b9: add r10, rax
    r10 = t269;

    // 0x14291f4bc: imul r10, rdi
    r10 = t270;

    // 0x14291f4cd: mov rdi, r13
    rdi = v8724;

    // 0x14291f4e1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7538;

    // 0x14291f4e5: mov rbx, rsi
    rbx = v9000;

    // 0x14291f4e8: xor rbx, rax
    rbx = t271;

    // 0x14291f4eb: imul rbx, rax
    rbx = t272;

    // 0x14291f4ef: mov rcx, rbx
    rcx = v9011;

    // 0x14291f4f2: shr rcx, 0x3c
    rcx = t273;

    // 0x14291f4f6: mov rdx, rbx
    rdx = v9011;

    // 0x14291f4f9: shr rdx, 0x20
    rdx = t274;

    // 0x14291f4fd: shr rdx, cl
    rdx = t275;

    // 0x14291f50a: mov r8, qword ptr [rbp - 0x48]
    r8 = v7173;

    // 0x14291f50e: mov r15, qword ptr [rbp - 0x30]
    r15 = v7299;

    // 0x14291f516: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7450;

    // 0x14291f51d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7887;

    // 0x14291f524: mov r11, qword ptr [rbp - 0x98]
    r11 = v7906;

    // 0x14291f52f: xor rdx, rbx
    rdx = t276;

    // 0x14291f532: imul rdx, rax
    rdx = t277;

    // 0x14291f540: mov r11, rsi
    r11 = v9000;

    // 0x14291f543: mov rax, rsi
    rax = v9000;

    // 0x14291f546: xor r11, r8
    r11 = t278;

    // 0x14291f549: imul r11, r8
    r11 = t279;

    // 0x14291f54d: mov rcx, r11
    rcx = v9098;

    // 0x14291f550: shr rcx, 0x3c
    rcx = t280;

    // 0x14291f554: mov rsi, r11
    rsi = v9098;

    // 0x14291f557: shr rsi, 0x20
    rsi = t281;

    // 0x14291f55b: shr rsi, cl
    rsi = t282;

    // 0x14291f55e: xor rsi, r11
    rsi = t283;

    // 0x14291f561: imul rsi, r8
    rsi = t284;

    // 0x14291f565: xor rdx, rsi
    rdx = t285;

    // 0x14291f572: mov r11, rax
    r11 = v9089;

    // 0x14291f575: xor r11, r8
    r11 = t286;

    // 0x14291f578: imul r11, r8
    r11 = t287;

    // 0x14291f57c: mov rcx, r11
    rcx = v9156;

    // 0x14291f57f: shr rcx, 0x3c
    rcx = t288;

    // 0x14291f583: mov rbx, r11
    rbx = v9156;

    // 0x14291f586: shr rbx, 0x20
    rbx = t289;

    // 0x14291f58a: shr rbx, cl
    rbx = t290;

    // 0x14291f597: xor rcx, rdx
    rcx = t291;

    // 0x14291f59a: xor rbx, r11
    rbx = t292;

    // 0x14291f59d: imul rbx, r8
    rbx = t293;

    // 0x14291f5a1: xor rbx, rsi
    rbx = t294;

    // 0x14291f5ae: xor r11, rbx
    r11 = t295;

    // 0x14291f5ba: lea r13, [r12 + r10]
    r13 = t296;

    // 0x14291f5be: add r13, r14
    r13 = t297;

    // 0x14291f5cb: sub r8, r13
    r8 = t298;

    // 0x14291f5ce: imul r8, r15
    r8 = v9244;

    // 0x14291f5d2: or r11, rcx
    r11 = t299;

    // 0x14291f5d5: sete bl
    rbx = t300;

    // 0x14291f5e2: mov rdi, rax
    rdi = v9089;

    // 0x14291f5e5: mov rdx, rax
    rdx = v9089;

    // 0x14291f5e8: xor rdx, r11
    rdx = t301;

    // 0x14291f5eb: imul rdx, r11
    rdx = t302;

    // 0x14291f5ef: mov rcx, rdx
    rcx = v9278;

    // 0x14291f5f2: shr rcx, 0x3c
    rcx = t303;

    // 0x14291f5f6: mov rax, rdx
    rax = v9278;

    // 0x14291f5f9: shr rax, 0x20
    rax = t304;

    // 0x14291f5fd: shr rax, cl
    rax = t305;

    // 0x14291f600: xor rax, rdx
    rax = t306;

    // 0x14291f603: imul rax, r11
    rax = t307;

    // 0x14291f607: and r9b, bl
    r9 = t308;

    // 0x14291f60a: xor rax, rsi
    rax = t309;

    // 0x14291f61c: sete dl
    rdx = t310;

    // 0x14291f61f: mov r11, rdx
    r11 = v9349;

    // 0x14291f62c: xor rdi, rax
    rdi = t311;

    // 0x14291f62f: imul rdi, rax
    rdi = t312;

    // 0x14291f633: mov rcx, rdi
    rcx = v9362;

    // 0x14291f636: shr rcx, 0x3c
    rcx = t313;

    // 0x14291f63a: mov rbx, rdi
    rbx = v9362;

    // 0x14291f63d: shr rbx, 0x20
    rbx = t314;

    // 0x14291f641: shr rbx, cl
    rbx = t315;

    // 0x14291f644: movzx ecx, r9b
    rcx = t316;

    // 0x14291f648: and r11d, ecx
    r11 = t317;

    // 0x14291f64b: xor rbx, rdi
    rbx = t318;

    // 0x14291f64e: imul rbx, rax
    rbx = t319;

    // 0x14291f652: xor rbx, rsi
    rbx = t320;

    // 0x14291f655: sub rbx, r14
    rbx = t321;

    // 0x14291f658: sub rbx, r12
    rbx = t322;

    // 0x14291f65b: sub rbx, r10
    rbx = t323;

    // 0x14291f65e: sub rbx, r8
    rbx = t324;

    // 0x14291f66b: add rax, rbx
    rax = t325;

    // 0x14291f66e: mov r10, qword ptr [rbp - 0x80]
    r10 = v8345;

    // 0x14291f672: add r13, r10
    r13 = t326;

    // 0x14291f675: add r13, r8
    r13 = t327;

    // 0x14291f678: imul rax, r11
    rax = t328;

    // 0x14291f686: add r13, rcx
    r13 = t329;

    // 0x14291f689: add r13, rax
    r13 = t330;

    // 0x14291f69a: mov r12, qword ptr [rbp - 0x40]
    r12 = v6988;

    // 0x14291f6a1: mov rax, qword ptr [rbp - 0x90]
    rax = v8358;

    // 0x14291f6a8: sub rax, rcx
    rax = t331;

    // 0x14291f6b5: add rdx, rax
    rdx = t332;

    // 0x14291f6b8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8430;

    // 0x14291f6bf: or rsi, qword ptr [rbp - 0xb0]
    rsi = t333;

    // 0x14291f6c9: mov r8, r12
    r8 = v9516;

    // 0x14291f6ce: mov bl, byte ptr [rbp - 1]
    rbx = t334;

    // 0x14291f6d3: or rsi, qword ptr [rbp - 0xb8]
    rsi = t335;

    // 0x14291f6e4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7519;

    // 0x14291f6e8: mov rsi, qword ptr [rsi + rdi]
    rsi = v9057;

    // 0x14291f6f0: setne sil
    rsi = t336;

    // 0x14291f6f4: or r11, r15
    r11 = t337;

    // 0x14291f6f7: mov r12, r11
    r12 = v9595;

    // 0x14291f714: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7231;

    // 0x14291f718: mov r8, r10
    r8 = v9463;

    // 0x14291f72f: add r15, qword ptr [rbp - 0x28]
    r15 = t338;

    // 0x14291f733: or sil, bl
    rsi = t336;

    // 0x14291f736: and sil, al
    rsi = t339;

    // 0x14291f739: imul r15, qword ptr [rbp - 0x18]
    r15 = t340;

    // 0x14291f74e: sub r14, r15
    r14 = t341;

    // 0x14291f75b: add r9, r14
    r9 = t342;

    // 0x14291f75e: mov r8, qword ptr [rbp - 0x20]
    r8 = v8743;

    // 0x14291f762: imul r9, r8
    r9 = v9701;

    // 0x14291f766: mov r13, qword ptr [rbp - 0x78]
    r13 = v8898;

    // 0x14291f76a: or r8, r13
    r8 = t343;

    // 0x14291f76d: mov rax, r12
    rax = v9602;

    // 0x14291f774: mov rbx, r12
    rbx = v9602;

    // 0x14291f777: or rbx, r8
    rbx = t344;

    // 0x14291f77a: movzx esi, sil
    rsi = t345;

    // 0x14291f77e: or rbx, rsi
    rbx = t346;

    // 0x14291f781: imul rdx, rbx
    rdx = t347;

    // 0x14291f785: add rdi, rdx
    rdi = t348;

    // 0x14291f788: mov r12, qword ptr [rbp - 0x60]
    r12 = v7582;

    // 0x14291f78c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9495;

    // 0x14291f799: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7810;

    // 0x14291f79d: add rcx, qword ptr [rbp - 0x68]
    rcx = t349;

    // 0x14291f7a1: or rsi, r8
    rsi = t350;

    // 0x14291f7a4: imul rsi, rcx
    rsi = t351;

    // 0x14291f7a8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7842;

    // 0x14291f7af: sub rcx, rsi
    rcx = t352;

    // 0x14291f7b2: add rsi, qword ptr [rbp - 0x48]
    rsi = t353;

    // 0x14291f7b6: imul rcx, rax
    rcx = t354;

    // 0x14291f7ba: add rsi, rcx
    rsi = t355;

    // 0x14291f7cf: mov rax, qword ptr [rbp - 0x40]
    rax = v6988;

    // 0x14291f7d6: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7342;

    // 0x14291f7dd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7538;

    // 0x14291f7e1: sub rcx, rdi
    rcx = t356;

    // 0x14291f7e4: sub rcx, rdx
    rcx = t357;

    // 0x14291f7f1: add rsi, rcx
    rsi = t358;

    // 0x14291f7f4: imul rsi, rbx
    rsi = t359;

    // 0x14291f808: add rdi, rsi
    rdi = t360;

    // 0x14291f82a: mov rax, qword ptr [rbp - 0x38]
    rax = v9580;

    // 0x14291f831: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8457;

    // 0x14291f835: imul rsi, rbx
    rsi = t361;

    // 0x14291f83c: lea rdi, [rsi + rax]
    rdi = t362;

    // 0x14291f840: sub rdx, rsi
    rdx = t363;

    // 0x14291f84d: add rsi, rdx
    rsi = t364;

    // 0x14291f850: imul rsi, r8
    rsi = t365;

    // 0x14291f854: add rsi, rdi
    rsi = t366;

    // 0x14291f85f: add r14, qword ptr [rbp - 0xa8]
    r14 = t367;

    // 0x14291f866: sub r14, r9
    r14 = t368;

    // 0x14291f873: add rdx, r14
    rdx = t369;

    // 0x14291f876: imul rdx, r13
    rdx = t370;

    // 0x14291f87a: add r15, r11
    r15 = t371;

    // 0x14291f87d: add r15, r9
    r15 = t372;

    // 0x14291f88a: add rax, r15
    rax = t373;

    // 0x14291f88d: add rax, rdx
    rax = t374;

    // 0x14291f898: add r10, qword ptr [rbp - 0xc8]
    r10 = t375;

    // 0x14291f8b1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8241;

    // 0x14291f8b8: imul rax, rcx
    rax = v10111;

    // 0x14291f8c6: imul rcx, rdx
    rcx = v10119;

    // 0x14291f8de: imul rdx, rbx
    rdx = t376;

    // 0x14291f8e2: sub rcx, rdx
    rcx = t377;

    // 0x14291f8ef: add rsi, rcx
    rsi = t378;

    // 0x14291f8f2: imul rsi, r8
    rsi = t379;

    // 0x14291f8f6: sub rcx, rsi
    rcx = t380;

    // 0x14291f8f9: mov rdi, rcx
    rdi = v10169;

    // 0x14291f906: add rcx, rdi
    rcx = t381;

    // 0x14291f909: imul rcx, qword ptr [rbp - 0x30]
    rcx = t382;

    // 0x14291f912: add rax, rdx
    rax = t383;

    // 0x14291f915: add rax, rsi
    rax = t384;

    // 0x14291f918: add rax, rcx
    rax = t385;

    // 0x14291f925: add rcx, rax
    rcx = t386;

    // 0x14291f928: add rcx, qword ptr [rbp - 0x10]
    rcx = t387;

    // 0x14291f933: pop rbp
    rbp = v6060;

    // 0x1403c82e5: mov rsp, r12
    rsp = v9769;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9761;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9838;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9920;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c82f5: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t402;
    *(uint8_t*)0x7fff001fee96 = t403;
    *(uint8_t*)0x7fff001fee95 = t404;
    *(uint8_t*)0x7fff001fee94 = t405;
    *(uint8_t*)0x7fff001fee93 = t406;
    *(uint8_t*)0x7fff001fee92 = t407;
    *(uint8_t*)0x7fff001fee91 = t408;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404009e7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ccb776: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ccb784: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141ccb799: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14291ee2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14291ee63: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb8502beeb083124e;

    // 0x14291ee6c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x14291ee7d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf6c3756498eebfda;

    // 0x14291ee8e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf6c3756498eebfd9;

    // 0x14291eecc: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x14291eefd: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2992;

    // 0x14291ef1b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3022;

    // 0x14291ef37: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3050;

    // 0x14291ef4e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2972;

    // 0x14291ef60: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3118;

    // 0x14291ef79: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t472;
    *(uint8_t*)0x7fff001fedce = t473;
    *(uint8_t*)0x7fff001fedcd = t474;
    *(uint8_t*)0x7fff001fedcc = t475;
    *(uint8_t*)0x7fff001fedcb = t476;
    *(uint8_t*)0x7fff001fedca = t477;
    *(uint8_t*)0x7fff001fedc9 = t478;
    *(uint64_t*)0x7fff001fedc8 = v3146;

    // 0x14291efb0: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x14291efd4: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x14291efdf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3269;

    // 0x14291f00a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3161;

    // 0x14291f014: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3338;

    // 0x14291f0d7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3357;

    // 0x14291f111: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3629;

    // 0x14291f115: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3401;

    // 0x14291f123: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x4d;
    *(uint8_t*)0x7fff001fed5e = 0xc8;
    *(uint8_t*)0x7fff001fed5d = 0x7c;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0x66;
    *(uint8_t*)0x7fff001fed5a = 0xef;
    *(uint8_t*)0x7fff001fed59 = 0x1b;
    *(uint64_t*)0x7fff001fed58 = v3661;

    // 0x14291f146: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t479;
    *(uint8_t*)0x7fff001fed96 = t480;
    *(uint8_t*)0x7fff001fed95 = t481;
    *(uint8_t*)0x7fff001fed94 = t482;
    *(uint8_t*)0x7fff001fed93 = t483;
    *(uint8_t*)0x7fff001fed92 = t484;
    *(uint8_t*)0x7fff001fed91 = t485;
    *(uint64_t*)0x7fff001fed90 = v3706;

    // 0x14291f152: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3725;

    // 0x14291f199: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xae9e7db6b2ba3f0f;

    // 0x14291f239: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t486;
    *(uint8_t*)0x7fff001fed86 = t487;
    *(uint8_t*)0x7fff001fed85 = t488;
    *(uint8_t*)0x7fff001fed84 = t489;
    *(uint8_t*)0x7fff001fed83 = t490;
    *(uint8_t*)0x7fff001fed82 = t491;
    *(uint8_t*)0x7fff001fed81 = t492;
    *(uint64_t*)0x7fff001fed80 = v3995;

    // 0x14291f25a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v4033;

    // 0x14291f26e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4059;

    // 0x14291f285: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3880;

    // 0x14291f2c9: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4163;

    // 0x14291f2d1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t500;
    *(uint8_t*)0x7fff001feda6 = t501;
    *(uint8_t*)0x7fff001feda5 = t502;
    *(uint8_t*)0x7fff001feda4 = t503;
    *(uint8_t*)0x7fff001feda3 = t504;
    *(uint8_t*)0x7fff001feda2 = t505;
    *(uint8_t*)0x7fff001feda1 = t506;
    *(uint64_t*)0x7fff001feda0 = v4176;

    // 0x14291f2e6: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fed4f = t507;
    *(uint8_t*)0x7fff001fed4e = t508;
    *(uint8_t*)0x7fff001fed4d = t509;
    *(uint8_t*)0x7fff001fed4c = t510;
    *(uint8_t*)0x7fff001fed4b = t511;
    *(uint8_t*)0x7fff001fed4a = t512;
    *(uint8_t*)0x7fff001fed49 = t513;
    *(uint64_t*)0x7fff001fed48 = v3686;

    // 0x14291f2f2: mov qword ptr [r10 + rcx], rdi
    *(uint64_t*)0x7fff001fed48 = v4206;

    // 0x14291f312: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t514;
    *(uint8_t*)0x7fff001fedae = t515;
    *(uint8_t*)0x7fff001fedad = t516;
    *(uint8_t*)0x7fff001fedac = t517;
    *(uint8_t*)0x7fff001fedab = t518;
    *(uint8_t*)0x7fff001fedaa = t519;
    *(uint8_t*)0x7fff001feda9 = t520;
    *(uint64_t*)0x7fff001feda8 = v4248;

    // 0x14291f329: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4272;

    // 0x14291f35c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t521;
    *(uint8_t*)0x7fff001fee0e = t522;
    *(uint8_t*)0x7fff001fee0d = t523;
    *(uint8_t*)0x7fff001fee0c = t524;
    *(uint8_t*)0x7fff001fee0b = t525;
    *(uint8_t*)0x7fff001fee0a = t526;
    *(uint8_t*)0x7fff001fee09 = t527;
    *(uint64_t*)0x7fff001fee08 = v4343;

    // 0x14291f413: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4558;

    // 0x14291f460: cmp r15, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x14291f491: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4710;

    // 0x14291f49f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t529;
    *(uint8_t*)0x7fff001fed8e = t530;
    *(uint8_t*)0x7fff001fed8d = t531;
    *(uint8_t*)0x7fff001fed8c = t532;
    *(uint8_t*)0x7fff001fed8b = t533;
    *(uint8_t*)0x7fff001fed8a = t534;
    *(uint8_t*)0x7fff001fed89 = t535;
    *(uint64_t*)0x7fff001fed88 = v4739;

    // 0x14291f4d0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3c2c29d6db28a92c;

    // 0x14291f512: mov qword ptr [rcx + r15], r8
    *(uint8_t*)0x7fff001fed4f = 0x92;
    *(uint8_t*)0x7fff001fed4e = 0xea;
    *(uint8_t*)0x7fff001fed4d = 0xac;
    *(uint8_t*)0x7fff001fed4c = 0xd8;
    *(uint8_t*)0x7fff001fed4b = 0x4b;
    *(uint8_t*)0x7fff001fed4a = 0x10;
    *(uint8_t*)0x7fff001fed49 = 0x94;
    *(uint64_t*)0x7fff001fed48 = v4854;

    // 0x14291f52b: mov qword ptr [r11 + r8], rcx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4869;

    // 0x14291f619: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5efdf86ab852f8d1;

    // 0x14291f68c: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5304;

    // 0x14291f6ec: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5389;

    // 0x14291f770: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5411;

    // 0x14291f77a: movzx esi, sil
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x14291f790: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v5580;

    // 0x14291f794: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t538;
    *(uint8_t*)0x7fff001fee4e = t539;
    *(uint8_t*)0x7fff001fee4d = t540;
    *(uint8_t*)0x7fff001fee4c = t541;
    *(uint8_t*)0x7fff001fee4b = t542;
    *(uint8_t*)0x7fff001fee4a = t543;
    *(uint8_t*)0x7fff001fee49 = t544;
    *(uint64_t*)0x7fff001fee48 = v5570;

    // 0x14291f7bd: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t545;
    *(uint8_t*)0x7fff001feece = t546;
    *(uint8_t*)0x7fff001feecd = t547;
    *(uint8_t*)0x7fff001feecc = t548;
    *(uint8_t*)0x7fff001feecb = t549;
    *(uint8_t*)0x7fff001feeca = t550;
    *(uint8_t*)0x7fff001feec9 = t551;
    *(uint64_t*)0x7fff001feec8 = v5647;

    // 0x14291f80b: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t552;
    *(uint8_t*)0x7fff001fef36 = t553;
    *(uint8_t*)0x7fff001fef35 = t554;
    *(uint8_t*)0x7fff001fef34 = t555;
    *(uint8_t*)0x7fff001fef33 = t556;
    *(uint8_t*)0x7fff001fef32 = t557;
    *(uint8_t*)0x7fff001fef31 = t558;
    *(uint64_t*)0x7fff001fef30 = v5729;

    // 0x14291f857: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5807;

    // 0x14291f890: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5882;

    // 0x14291f89f: mov qword ptr [r12 + 0x1a8], r10
    *(uint64_t*)0x7fff001fefe8 = v5901;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6064;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v6150;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t560;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6211;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t561;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6302;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t562;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6363;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t563;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5738;
    *(uint8_t*)0x7fff001fef8e = v5739;
    *(uint8_t*)0x7fff001fef8d = v5740;
    *(uint8_t*)0x7fff001fef8c = v5741;
    *(uint8_t*)0x7fff001fef8b = v5742;
    *(uint8_t*)0x7fff001fef8a = v5743;
    *(uint8_t*)0x7fff001fef89 = v5744;
    *(uint128_t*)0x7fff001fef88 = v6394;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t564;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6425;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t565;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5656;
    *(uint8_t*)0x7fff001fef26 = v5657;
    *(uint8_t*)0x7fff001fef25 = v5658;
    *(uint8_t*)0x7fff001fef24 = v5659;
    *(uint8_t*)0x7fff001fef23 = v5660;
    *(uint8_t*)0x7fff001fef22 = v5661;
    *(uint8_t*)0x7fff001fef21 = v5662;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6606;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t566;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6697;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t567;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6758;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5594;
    *(uint8_t*)0x7fff001feea6 = v5595;
    *(uint8_t*)0x7fff001feea5 = v5596;
    *(uint8_t*)0x7fff001feea4 = v5597;
    *(uint8_t*)0x7fff001feea3 = v5598;
    *(uint8_t*)0x7fff001feea2 = v5599;
    *(uint8_t*)0x7fff001feea1 = v5600;
    *(uint8_t*)0x7fff001fee9f = v5583;
    *(uint8_t*)0x7fff001fee9e = v5584;
    *(uint8_t*)0x7fff001fee9d = v5585;
    *(uint8_t*)0x7fff001fee9c = v5586;
    *(uint8_t*)0x7fff001fee9b = v5587;
    *(uint8_t*)0x7fff001fee9a = v5588;
    *(uint8_t*)0x7fff001fee99 = v5589;
    *(uint128_t*)0x7fff001fee98 = v6849;

    // 0x14007ff2a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee98 = v6904;

    // 0x14007ff3b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff038 = v6925;

    // 0x14291ee2f: push rbp
    *(uint8_t*)0x7fff001fee87 = t569;
    *(uint8_t*)0x7fff001fee86 = t570;
    *(uint8_t*)0x7fff001fee85 = t571;
    *(uint8_t*)0x7fff001fee84 = t572;
    *(uint8_t*)0x7fff001fee83 = t573;
    *(uint8_t*)0x7fff001fee82 = t574;
    *(uint8_t*)0x7fff001fee81 = t575;
    *(uint64_t*)0x7fff001fee80 = v6060;

    // 0x14291ee63: cmp r11, rax
    *(bytes<0>*)<sym> = 0x83b60bfbdf603f3e;

    // 0x14291ee6c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee70 = v7016;

    // 0x14291ee7d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc2295571c7cbecca;

    // 0x14291ee8e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc2295571c7cbecc9;

    // 0x14291ee94: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee7f = 0x0;

    // 0x14291eecc: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee68 = v7123;

    // 0x14291eefd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fee3f = 0x66;
    *(uint8_t*)0x7fff001fee3e = 0x46;
    *(uint8_t*)0x7fff001fee3d = 0xc;
    *(uint8_t*)0x7fff001fee3c = 0x24;
    *(uint8_t*)0x7fff001fee3b = 0xba;
    *(uint8_t*)0x7fff001fee3a = 0x32;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = v7173;

    // 0x14291ef1b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee58 = v7203;

    // 0x14291ef37: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v7231;

    // 0x14291ef4e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fee30 = v7153;

    // 0x14291ef60: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee50 = v7299;

    // 0x14291ef79: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fee1f = t576;
    *(uint8_t*)0x7fff001fee1e = t577;
    *(uint8_t*)0x7fff001fee1d = t578;
    *(uint8_t*)0x7fff001fee1c = t579;
    *(uint8_t*)0x7fff001fee1b = t580;
    *(uint8_t*)0x7fff001fee1a = t581;
    *(uint8_t*)0x7fff001fee19 = t582;
    *(uint64_t*)0x7fff001fee18 = v7327;

    // 0x14291efb0: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fee47 = 0xfa;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0xe2;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0x9d;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0x7;
    *(uint64_t*)0x7fff001fee40 = v6988;

    // 0x14291efd4: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee60 = v7048;

    // 0x14291efdf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa5;
    *(uint8_t*)0x7fff001fedc6 = 0xc1;
    *(uint8_t*)0x7fff001fedc5 = 0xab;
    *(uint8_t*)0x7fff001fedc4 = 0xdb;
    *(uint8_t*)0x7fff001fedc3 = 0xfe;
    *(uint8_t*)0x7fff001fedc2 = 0x2;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v7450;

    // 0x14291f00a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v7342;

    // 0x14291f014: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fee48 = v7519;

    // 0x14291f0d7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee2f = t583;
    *(uint8_t*)0x7fff001fee2e = t584;
    *(uint8_t*)0x7fff001fee2d = t585;
    *(uint8_t*)0x7fff001fee2c = t586;
    *(uint8_t*)0x7fff001fee2b = t587;
    *(uint8_t*)0x7fff001fee2a = t588;
    *(uint8_t*)0x7fff001fee29 = t589;
    *(uint64_t*)0x7fff001fee28 = v7538;

    // 0x14291f111: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fee37 = 0x99;
    *(uint8_t*)0x7fff001fee36 = 0xb9;
    *(uint8_t*)0x7fff001fee35 = 0xf3;
    *(uint8_t*)0x7fff001fee34 = 0xdb;
    *(uint8_t*)0x7fff001fee33 = 0x45;
    *(uint8_t*)0x7fff001fee32 = 0xcd;
    *(uint8_t*)0x7fff001fee31 = 0xc0;
    *(uint64_t*)0x7fff001fee30 = v7810;

    // 0x14291f115: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v7582;

    // 0x14291f123: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fedaf = 0x99;
    *(uint8_t*)0x7fff001fedae = 0xb9;
    *(uint8_t*)0x7fff001fedad = 0xf3;
    *(uint8_t*)0x7fff001fedac = 0xdb;
    *(uint8_t*)0x7fff001fedab = 0x45;
    *(uint8_t*)0x7fff001fedaa = 0xcd;
    *(uint8_t*)0x7fff001feda9 = 0xc0;
    *(uint64_t*)0x7fff001feda8 = v7842;

    // 0x14291f146: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fede7 = t590;
    *(uint8_t*)0x7fff001fede6 = t591;
    *(uint8_t*)0x7fff001fede5 = t592;
    *(uint8_t*)0x7fff001fede4 = t593;
    *(uint8_t*)0x7fff001fede3 = t594;
    *(uint8_t*)0x7fff001fede2 = t595;
    *(uint8_t*)0x7fff001fede1 = t596;
    *(uint64_t*)0x7fff001fede0 = v7887;

    // 0x14291f152: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fedef = t597;
    *(uint8_t*)0x7fff001fedee = t598;
    *(uint8_t*)0x7fff001feded = t599;
    *(uint8_t*)0x7fff001fedec = t600;
    *(uint8_t*)0x7fff001fedeb = t601;
    *(uint8_t*)0x7fff001fedea = t602;
    *(uint8_t*)0x7fff001fede9 = t603;
    *(uint64_t*)0x7fff001fede8 = v7906;

    // 0x14291f199: cmp r12, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x14291f1cb: and edx, eax
    *(bytes<0>*)<sym> = t605;

    // 0x14291f239: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fedd7 = t606;
    *(uint8_t*)0x7fff001fedd6 = t607;
    *(uint8_t*)0x7fff001fedd5 = t608;
    *(uint8_t*)0x7fff001fedd4 = t609;
    *(uint8_t*)0x7fff001fedd3 = t610;
    *(uint8_t*)0x7fff001fedd2 = t611;
    *(uint8_t*)0x7fff001fedd1 = t612;
    *(uint64_t*)0x7fff001fedd0 = v8177;

    // 0x14291f25a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedcf = t613;
    *(uint8_t*)0x7fff001fedce = t614;
    *(uint8_t*)0x7fff001fedcd = t615;
    *(uint8_t*)0x7fff001fedcc = t616;
    *(uint8_t*)0x7fff001fedcb = t617;
    *(uint8_t*)0x7fff001fedca = t618;
    *(uint8_t*)0x7fff001fedc9 = t619;
    *(uint64_t*)0x7fff001fedc8 = v8215;

    // 0x14291f26e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8241;

    // 0x14291f285: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fedbf = t620;
    *(uint8_t*)0x7fff001fedbe = t621;
    *(uint8_t*)0x7fff001fedbd = t622;
    *(uint8_t*)0x7fff001fedbc = t623;
    *(uint8_t*)0x7fff001fedbb = t624;
    *(uint8_t*)0x7fff001fedba = t625;
    *(uint8_t*)0x7fff001fedb9 = t626;
    *(uint64_t*)0x7fff001fedb8 = v8062;

    // 0x14291f2c9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0xc7;
    *(uint8_t*)0x7fff001fee05 = 0xc1;
    *(uint8_t*)0x7fff001fee04 = 0x1b;
    *(uint8_t*)0x7fff001fee03 = 0x7;
    *(uint8_t*)0x7fff001fee02 = 0x84;
    *(uint8_t*)0x7fff001fee01 = 0x99;
    *(uint64_t*)0x7fff001fee00 = v8345;

    // 0x14291f2d1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedf7 = t627;
    *(uint8_t*)0x7fff001fedf6 = t628;
    *(uint8_t*)0x7fff001fedf5 = t629;
    *(uint8_t*)0x7fff001fedf4 = t630;
    *(uint8_t*)0x7fff001fedf3 = t631;
    *(uint8_t*)0x7fff001fedf2 = t632;
    *(uint8_t*)0x7fff001fedf1 = t633;
    *(uint64_t*)0x7fff001fedf0 = v8358;

    // 0x14291f2e6: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fed9f = t634;
    *(uint8_t*)0x7fff001fed9e = t635;
    *(uint8_t*)0x7fff001fed9d = t636;
    *(uint8_t*)0x7fff001fed9c = t637;
    *(uint8_t*)0x7fff001fed9b = t638;
    *(uint8_t*)0x7fff001fed9a = t639;
    *(uint8_t*)0x7fff001fed99 = t640;
    *(uint64_t*)0x7fff001fed98 = v7867;

    // 0x14291f2f2: mov qword ptr [r10 + rcx], rdi
    *(uint64_t*)0x7fff001fed98 = v8388;

    // 0x14291f312: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedff = t641;
    *(uint8_t*)0x7fff001fedfe = t642;
    *(uint8_t*)0x7fff001fedfd = t643;
    *(uint8_t*)0x7fff001fedfc = t644;
    *(uint8_t*)0x7fff001fedfb = t645;
    *(uint8_t*)0x7fff001fedfa = t646;
    *(uint8_t*)0x7fff001fedf9 = t647;
    *(uint64_t*)0x7fff001fedf8 = v8430;

    // 0x14291f321: movzx eax, dl
    *(bytes<0>*)<sym> = t648;
    *(bytes<0>*)<sym> = t649;

    // 0x14291f324: and ecx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x14291f329: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = t651;
    *(uint8_t*)0x7fff001fee6e = t652;
    *(uint8_t*)0x7fff001fee6d = t653;
    *(uint8_t*)0x7fff001fee6c = t654;
    *(uint8_t*)0x7fff001fee6b = t655;
    *(uint8_t*)0x7fff001fee6a = t656;
    *(uint8_t*)0x7fff001fee69 = t657;
    *(uint64_t*)0x7fff001fee68 = v8457;

    // 0x14291f35c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee5f = t658;
    *(uint8_t*)0x7fff001fee5e = t659;
    *(uint8_t*)0x7fff001fee5d = t660;
    *(uint8_t*)0x7fff001fee5c = t661;
    *(uint8_t*)0x7fff001fee5b = t662;
    *(uint8_t*)0x7fff001fee5a = t663;
    *(uint8_t*)0x7fff001fee59 = t664;
    *(uint64_t*)0x7fff001fee58 = v8528;

    // 0x14291f413: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v8743;

    // 0x14291f460: cmp r15, rcx
    *(bytes<0>*)<sym> = t665;

    // 0x14291f48b: movzx ecx, sil
    *(bytes<0>*)<sym> = t666;
    *(bytes<0>*)<sym> = t667;

    // 0x14291f48f: and edi, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x14291f491: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fee0f = t669;
    *(uint8_t*)0x7fff001fee0e = t670;
    *(uint8_t*)0x7fff001fee0d = t671;
    *(uint8_t*)0x7fff001fee0c = t672;
    *(uint8_t*)0x7fff001fee0b = t673;
    *(uint8_t*)0x7fff001fee0a = t674;
    *(uint8_t*)0x7fff001fee09 = t675;
    *(uint64_t*)0x7fff001fee08 = v8898;

    // 0x14291f49f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001feddf = t676;
    *(uint8_t*)0x7fff001fedde = t677;
    *(uint8_t*)0x7fff001feddd = t678;
    *(uint8_t*)0x7fff001feddc = t679;
    *(uint8_t*)0x7fff001feddb = t680;
    *(uint8_t*)0x7fff001fedda = t681;
    *(uint8_t*)0x7fff001fedd9 = t682;
    *(uint64_t*)0x7fff001fedd8 = v8927;

    // 0x14291f4d0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x79209e40a05d61c;

    // 0x14291f512: mov qword ptr [rcx + r15], r8
    *(uint64_t*)0x7fff001fed98 = v9042;

    // 0x14291f52b: mov qword ptr [r11 + r8], rcx
    *(uint8_t*)0x7fff001fed9f = 0xa5;
    *(uint8_t*)0x7fff001fed9e = 0xc1;
    *(uint8_t*)0x7fff001fed9d = 0xab;
    *(uint8_t*)0x7fff001fed9c = 0xdb;
    *(uint8_t*)0x7fff001fed9b = 0xfe;
    *(uint8_t*)0x7fff001fed9a = 0x2;
    *(uint8_t*)0x7fff001fed99 = 0x6f;
    *(uint64_t*)0x7fff001fed98 = v9057;

    // 0x14291f619: cmp rax, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x14291f644: movzx ecx, r9b
    *(bytes<0>*)<sym> = t684;
    *(bytes<0>*)<sym> = t685;

    // 0x14291f648: and r11d, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x14291f68c: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee77 = t687;
    *(uint8_t*)0x7fff001fee76 = t688;
    *(uint8_t*)0x7fff001fee75 = t689;
    *(uint8_t*)0x7fff001fee74 = t690;
    *(uint8_t*)0x7fff001fee73 = t691;
    *(uint8_t*)0x7fff001fee72 = t692;
    *(uint8_t*)0x7fff001fee71 = t693;
    *(uint64_t*)0x7fff001fee70 = v9495;

    // 0x14291f6ec: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fee4f = 0xa5;
    *(uint8_t*)0x7fff001fee4e = 0xc1;
    *(uint8_t*)0x7fff001fee4d = 0xab;
    *(uint8_t*)0x7fff001fee4c = 0xdb;
    *(uint8_t*)0x7fff001fee4b = 0xfe;
    *(uint8_t*)0x7fff001fee4a = 0x2;
    *(uint8_t*)0x7fff001fee49 = 0x6f;
    *(uint64_t*)0x7fff001fee48 = v9580;

    // 0x14291f770: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee57 = t694;
    *(uint8_t*)0x7fff001fee56 = t695;
    *(uint8_t*)0x7fff001fee55 = t696;
    *(uint8_t*)0x7fff001fee54 = t697;
    *(uint8_t*)0x7fff001fee53 = t698;
    *(uint8_t*)0x7fff001fee52 = t699;
    *(uint8_t*)0x7fff001fee51 = t700;
    *(uint64_t*)0x7fff001fee50 = v9602;

    // 0x14291f77a: movzx esi, sil
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x14291f790: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t703;
    *(uint8_t*)0x7fff001fee9e = t704;
    *(uint8_t*)0x7fff001fee9d = t705;
    *(uint8_t*)0x7fff001fee9c = t706;
    *(uint8_t*)0x7fff001fee9b = t707;
    *(uint8_t*)0x7fff001fee9a = t708;
    *(uint8_t*)0x7fff001fee99 = t709;
    *(uint64_t*)0x7fff001fee98 = v9771;

    // 0x14291f794: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001feea7 = t710;
    *(uint8_t*)0x7fff001feea6 = t711;
    *(uint8_t*)0x7fff001feea5 = t712;
    *(uint8_t*)0x7fff001feea4 = t713;
    *(uint8_t*)0x7fff001feea3 = t714;
    *(uint8_t*)0x7fff001feea2 = t715;
    *(uint8_t*)0x7fff001feea1 = t716;
    *(uint64_t*)0x7fff001feea0 = v9761;

    // 0x14291f7bd: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001fef27 = t717;
    *(uint8_t*)0x7fff001fef26 = t718;
    *(uint8_t*)0x7fff001fef25 = t719;
    *(uint8_t*)0x7fff001fef24 = t720;
    *(uint8_t*)0x7fff001fef23 = t721;
    *(uint8_t*)0x7fff001fef22 = t722;
    *(uint8_t*)0x7fff001fef21 = t723;
    *(uint64_t*)0x7fff001fef20 = v9838;

    // 0x14291f80b: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef8f = t724;
    *(uint8_t*)0x7fff001fef8e = t725;
    *(uint8_t*)0x7fff001fef8d = t726;
    *(uint8_t*)0x7fff001fef8c = t727;
    *(uint8_t*)0x7fff001fef8b = t728;
    *(uint8_t*)0x7fff001fef8a = t729;
    *(uint8_t*)0x7fff001fef89 = t730;
    *(uint64_t*)0x7fff001fef88 = v9920;

    // 0x14291f857: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = t731;
    *(uint8_t*)0x7fff001ff036 = t732;
    *(uint8_t*)0x7fff001ff035 = t733;
    *(uint8_t*)0x7fff001ff034 = t734;
    *(uint8_t*)0x7fff001ff033 = t735;
    *(uint8_t*)0x7fff001ff032 = t736;
    *(uint8_t*)0x7fff001ff031 = t737;
    *(uint64_t*)0x7fff001ff030 = v9998;

    // 0x14291f890: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff03f = t738;
    *(uint8_t*)0x7fff001ff03e = t739;
    *(uint8_t*)0x7fff001ff03d = t740;
    *(uint8_t*)0x7fff001ff03c = t741;
    *(uint8_t*)0x7fff001ff03b = t742;
    *(uint8_t*)0x7fff001ff03a = t743;
    *(uint8_t*)0x7fff001ff039 = t744;
    *(uint64_t*)0x7fff001ff038 = v10073;

    // 0x14291f89f: mov qword ptr [r12 + 0x1a8], r10
    *(uint8_t*)0x7fff001ff047 = t745;
    *(uint8_t*)0x7fff001ff046 = t746;
    *(uint8_t*)0x7fff001ff045 = t747;
    *(uint8_t*)0x7fff001ff044 = t748;
    *(uint8_t*)0x7fff001ff043 = t749;
    *(uint8_t*)0x7fff001ff042 = t750;
    *(uint8_t*)0x7fff001ff041 = t751;
    *(uint64_t*)0x7fff001ff040 = v10092;

    // 0x1403c82e8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x3c;
    *(uint8_t*)0x7fff001fee91 = 0x82;
    *(uint64_t*)0x7fff001fee90 = 0x1403c82ed;
```
