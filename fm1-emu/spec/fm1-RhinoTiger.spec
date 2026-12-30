# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RhinoTiger.webp

Name: fm1-RhinoTiger
Version: 1.4
Release: 1%{?dist}
Summary: A generative psytrance firmware, from dark psy to hi-tech. A kick, a rolling FM bass, percussion, a repeating line and an atmosphere play by themselves in eight worlds. Steer with four macro knobs and mutes; throw one-shot sounds or play sixteen effects on the keys. AUTO PLAY plays a whole set.
License: GPL-3.0
URL: https://github.com/hacha/rhinotiger
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rhinotiger-1.4.fwsc

%description
A generative psytrance firmware, from dark psy to hi-tech. A kick, a rolling FM bass, percussion, a repeating line and an atmosphere play by themselves in eight worlds. Steer with four macro knobs and mutes; throw one-shot sounds or play sixteen effects on the keys. AUTO PLAY plays a whole set.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4-1
- update to Wed Dec 30 2026-1