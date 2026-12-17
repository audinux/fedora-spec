# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-CHOPPAH.webp

Name: fm1-CHOPPAH
Version: 1.6
Release: 1%{?dist}
Summary: An Amen break chopper: five classic breaks cut into 16 slices on the white keys, hold one to loop it. The black keys are pads for rolls, reverse, freeze, tape stop, gate, filter and dub throws. A live generator, MATHCORE scenes, a four-slot FX chain, a DJ filter, and packs of your own breaks.
License: MPL-2.0
URL: https://github.com/profikid/fm1-break-choppah/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/choppah-1.6.fwsc

%description
An Amen break chopper: five classic breaks cut into 16 slices on the white keys, hold one to loop it. The black keys are pads for rolls, reverse, freeze, tape stop, gate, filter and dub throws. A live generator, MATHCORE scenes, a four-slot FX chain, a DJ filter, and packs of your own breaks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.6-1
- update to Thu Dec 17 2026-1