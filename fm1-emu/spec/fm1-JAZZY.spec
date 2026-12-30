# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-JAZZY.webp

Name: fm1-JAZZY
Version: 0.1.0
Release: 1.beta.2%{?dist}
Summary: JAZZY turns the FM-1 into a sound exploration instrument with 31 engines and over 1,200 factory sounds. Play analog, FM, wavetable and drum voices, chop breaks, and build patterns with one sound per track in four- or six-track mode.
License: GPL-3.0
URL: https://github.com/jazzyrhythmer/jazzy
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/jazzy-0.1.0-beta.2.fwsc

%description
JAZZY turns the FM-1 into a sound exploration instrument with 31 engines and over 1,200 factory sounds. Play analog, FM, wavetable and drum voices, chop breaks, and build patterns with one sound per track in four- or six-track mode.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.0-1.beta.2
- update to Wed Dec 30 2026-1