# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Tether.webp

Name: fm1-Tether
Version: 1.0
Release: 1%{?dist}
Summary: Tether turns a real FM-1 into the front panel of FM1.Pocket, the FM-1 emulator in your browser. Its keys, knobs and buttons play the page, and the page's screen and lights show on the unit. When no page is open, it works as a plain USB MIDI controller.
License: MIT
URL: https://github.com/utopick/fm1-pocket
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tether-1.0.fwsc

%description
Tether turns a real FM-1 into the front panel of FM1.Pocket, the FM-1 emulator in your browser. Its keys, knobs and buttons play the page, and the page's screen and lights show on the unit. When no page is open, it works as a plain USB MIDI controller.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1