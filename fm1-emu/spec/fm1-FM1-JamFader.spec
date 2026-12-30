# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1-JamFader.webp

Name: fm1-FM1-JamFader
Version: 0.1
Release: 1.beta%{?dist}
Summary: BETA. One FM-1 as a wireless crossfader for up to five others: the white keys are the fader, OCT- and OCT+ pick the two sides. Made for any FM-1 firmware with FM1-JAM, once it has the small volume add-on. Tested on real FM-1s, one as the fader and one as a deck.
License: MPL-2.0
URL: https://github.com/Element83-Music/fm1-jamfader
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1jamfader-0.1-beta.fwsc

%description
BETA. One FM-1 as a wireless crossfader for up to five others: the white keys are the fader, OCT- and OCT+ pick the two sides. Made for any FM-1 firmware with FM1-JAM, once it has the small volume add-on. Tested on real FM-1s, one as the fader and one as a deck.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1.beta
- update to Wed Dec 30 2026-1